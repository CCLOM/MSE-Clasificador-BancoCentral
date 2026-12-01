import csv
import inspect
import io
import os
import statistics
import pytest

from app import app, gestor_sesion
from engine.hechos import BilleteFact
from knowledge_base import metadata_normativa, reglas_circ_3_2025
from services.dictaminacion_service import ServicioDictaminacion
from services.validador import ErrorValidacionEsquema, ValidadorEsquemaEntrada


def _payload_base(**overrides):
    datos = {
        "sospecha_falsedad": False,
        "causal_autenticidad": "Ninguna",
        "familia_monetaria": "G",
        "tipo_cinta": "Ninguna",
        "union_piezas_distintas": False,
        "tipo_mensaje": "Ninguno",
        "area_faltante_cm2": 0.0,
        "una_sola_pieza": True,
        "porcentaje_superficie": 100.0,
        "suciedad_excesiva": False,
        "despintado_severo": False,
    }
    datos.update(overrides)
    return {
        "id_caso": "TC-UNIT",
        "origen_dato": "SINTETICO",
        "tiempo_humano_seg": 12.5,
        "atributos_billete": datos,
    }


def test_tc01_validacion_esquema_y_reglas_integridad():
    id_c, orig, t_hum, fact = ValidadorEsquemaEntrada.validar_payload(_payload_base())
    assert id_c == "TC-UNIT"
    assert orig == "SINTETICO"
    assert t_hum == 12.5
    assert isinstance(fact, BilleteFact)

    with pytest.raises(ErrorValidacionEsquema, match="RI-01"):
        ValidadorEsquemaEntrada.validar_payload(_payload_base(familia_monetaria=None))

    with pytest.raises(ErrorValidacionEsquema, match="RI-02"):
        ValidadorEsquemaEntrada.validar_payload(
            _payload_base(sospecha_falsedad=False, causal_autenticidad="Falsificacion_Evidente")
        )

    with pytest.raises(ErrorValidacionEsquema, match="RI-03"):
        ValidadorEsquemaEntrada.validar_payload(_payload_base(area_faltante_cm2=-1.5))

    with pytest.raises(ErrorValidacionEsquema, match="RI-04"):
        ValidadorEsquemaEntrada.validar_payload(_payload_base(area_faltante_cm2=0.0, porcentaje_superficie=85.0))


@pytest.mark.parametrize("causal,regla_esperada", [
    ("Ausencia_Seguridad", "RN-01"),
    ("Falsificacion_Evidente", "RN-02"),
    ("Alteracion_Denominacion", "RN-03"),
])
def test_tc02_prelacion_autenticidad_ppf(causal, regla_esperada):
    res = ServicioDictaminacion.ejecutar_dictamen(
        _payload_base(
            sospecha_falsedad=True,
            causal_autenticidad=causal,
            tipo_cinta="Opaca",
            familia_monetaria="F",
        )
    )
    assert res["dictamen"]["dictamen_final"] == "PPF"
    assert res["dictamen"]["autenticidad"] == "Presuntamente_Falso"
    assert res["dictamen"]["conservacion_valor"] == "No_Aplica"
    assert res["dictamen"]["aptitud_circular"] == "No_Aplica"
    assert res["trazabilidad_xai"]["reglas_activadas"] == [regla_esperada]


def test_tc03_fronteras_geometricas_y_nulidades():
    r_616 = ServicioDictaminacion.ejecutar_dictamen(_payload_base(area_faltante_cm2=6.16, porcentaje_superficie=92.5))
    assert r_616["dictamen"]["dictamen_final"] == "APTO"
    assert r_616["trazabilidad_xai"]["reglas_activadas"] == ["RN-10", "RN-22"]

    r_500 = ServicioDictaminacion.ejecutar_dictamen(
        _payload_base(area_faltante_cm2=45.0, una_sola_pieza=True, porcentaje_superficie=50.0)
    )
    assert r_500["dictamen"]["dictamen_final"] == "SIN_VALOR"
    assert r_500["trazabilidad_xai"]["reglas_activadas"] == ["RN-13"]

    r_501 = ServicioDictaminacion.ejecutar_dictamen(
        _payload_base(area_faltante_cm2=44.9, una_sola_pieza=True, porcentaje_superficie=50.1)
    )
    assert r_501["dictamen"]["dictamen_final"] == "CANJEABLE"
    assert r_501["dictamen"]["conservacion_valor"] == "Conserva_Valor"
    assert r_501["dictamen"]["aptitud_circular"] == "No_Apto"
    assert r_501["trazabilidad_xai"]["reglas_activadas"] == ["RN-14"]

    r_opaca = ServicioDictaminacion.ejecutar_dictamen(_payload_base(tipo_cinta="Opaca", familia_monetaria="F"))
    assert r_opaca["dictamen"]["dictamen_final"] == "SIN_VALOR"
    assert r_opaca["trazabilidad_xai"]["reglas_activadas"] == ["RN-04"]


@pytest.mark.parametrize("familia,regla_retiro", [
    ("B", "RN-15"), ("C", "RN-16"), ("D", "RN-17"), ("D1", "RN-18"), ("F", "RN-19")
])
def test_tc04_familias_en_retiro_vs_apta(familia, regla_retiro):
    res = ServicioDictaminacion.ejecutar_dictamen(_payload_base(familia_monetaria=familia))
    assert res["dictamen"]["dictamen_final"] == "NO_APTO"
    assert res["dictamen"]["conservacion_valor"] == "Conserva_Valor"
    assert res["trazabilidad_xai"]["reglas_activadas"] == ["RN-09", regla_retiro]


def test_tc05_tc09_trazabilidad_xai_y_semaforo_5_estados():
    casos_5_estados = [
        (_payload_base(sospecha_falsedad=True, causal_autenticidad="Ausencia_Seguridad"), "PPF", "PURPURA"),
        (_payload_base(tipo_cinta="Opaca"), "SIN_VALOR", "ROJO"),
        (_payload_base(area_faltante_cm2=30.0, una_sola_pieza=True, porcentaje_superficie=65.0), "CANJEABLE", "AMARILLO"),
        (_payload_base(familia_monetaria="F"), "NO_APTO", "NARANJA"),
        (_payload_base(), "APTO", "VERDE"),
    ]
    for payload, dictamen_esp, color_esp in casos_5_estados:
        res = ServicioDictaminacion.ejecutar_dictamen(payload)
        assert res["dictamen"]["dictamen_final"] == dictamen_esp
        assert res["dictamen"]["codigo_color_ui"] == color_esp
        assert res["trazabilidad_xai"]["version_normativa"] == "Circ-3-2025-v1.0"
        assert len(res["trazabilidad_xai"]["detalle_inferencia"]) >= 1
        assert "fundamento_legal" in res["trazabilidad_xai"]["detalle_inferencia"][0]


def test_tc06_endpoints_flask_y_exportacion_csv():
    gestor_sesion.limpiar_sesion()
    cliente = app.test_client()

    resp_post = cliente.post("/api/v1/dictaminar", json=_payload_base(familia_monetaria="F"))
    assert resp_post.status_code == 200
    data = resp_post.get_json()
    assert data["dictamen"]["dictamen_final"] == "NO_APTO"
    assert data["total_registros_sesion"] == 1

    resp_csv = cliente.get("/api/v1/sesion/exportar-csv")
    assert resp_csv.status_code == 200
    assert "text/csv" in resp_csv.mimetype
    filas = list(csv.DictReader(io.StringIO(resp_csv.data.decode("utf-8"))))
    assert len(filas) == 1
    assert filas[0]["dictamen_emitido"] == "NO_APTO"
    assert filas[0]["reglas_activadas"] == "RN-09;RN-19"


def test_tc07_bateria_50_casos_frontera_y_latencia_rete():
    base_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ruta_csv = os.path.join(base_root, "data", "Dataset_Casos_Sinteticos_Frontera.csv")
    assert os.path.exists(ruta_csv), f"No se encontró {ruta_csv}"

    latencias = []
    reglas_disparadas_total = set()

    with open(ruta_csv, mode="r", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))

    assert len(filas) == 50
    for fila in filas:
        payload = {
            "id_caso": fila["id_caso"],
            "origen_dato": fila["origen_dato"],
            "tiempo_humano_seg": 10.0,
            "atributos_billete": {
                "sospecha_falsedad": fila["sospecha_falsedad"] == "True",
                "causal_autenticidad": fila["causal_autenticidad"],
                "familia_monetaria": fila["familia_monetaria"],
                "tipo_cinta": fila["tipo_cinta"],
                "union_piezas_distintas": fila["union_piezas_distintas"] == "True",
                "tipo_mensaje": fila["tipo_mensaje"],
                "area_faltante_cm2": float(fila["area_faltante_cm2"]),
                "una_sola_pieza": fila["una_sola_pieza"] == "True",
                "porcentaje_superficie": float(fila["porcentaje_superficie"]),
                "suciedad_excesiva": fila["suciedad_excesiva"] == "True",
                "despintado_severo": fila["despintado_severo"] == "True",
            },
        }
        res = ServicioDictaminacion.ejecutar_dictamen(payload)
        latencias.append(res["telemetria"]["latencia_motor_ms"])
        reglas_disparadas_total.update(res["trazabilidad_xai"]["reglas_activadas"])

        assert res["dictamen"]["autenticidad"] == fila["gold_autenticidad"]
        assert res["dictamen"]["conservacion_valor"] == fila["gold_conservacion_valor"]
        assert res["dictamen"]["aptitud_circular"] == fila["gold_aptitud_circular"]
        assert res["dictamen"]["dictamen_final"] == fila["gold_dictamen_final"]
        assert ";".join(res["trazabilidad_xai"]["reglas_activadas"]) == fila["gold_reglas_activadas"]

    assert len(reglas_disparadas_total) == 22
    assert statistics.mean(latencias) < 100.0
    assert max(latencias) < 100.0


def test_tc08_aislamiento_base_conocimientos():
    fuente_reglas = inspect.getsource(reglas_circ_3_2025)
    fuente_meta = inspect.getsource(metadata_normativa)
    for prohibido in ("flask", "request", "jsonify", "render_template", "<html", "document."):
        assert prohibido not in fuente_reglas.lower()
        assert prohibido not in fuente_meta.lower()
