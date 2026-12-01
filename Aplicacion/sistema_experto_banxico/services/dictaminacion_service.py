import time
from engine.motor_rete import MotorDictamenBanxico
from knowledge_base.metadata_normativa import (
    CATALOGO_METADATOS_REGLAS,
    DISPOSICIONES_OPERATIVAS,
    VERSION_NORMATIVA_ACTUAL,
    FECHA_VIGENCIA_ACTUAL
)
from services.validador import ValidadorEsquemaEntrada


class ServicioDictaminacion:
    """Orquesta la validación, ejecución aislada del motor RETE y armado de trazabilidad XAI."""

    @staticmethod
    def construir_explicacion_xai(traza_acciones: list[dict]) -> list[dict]:
        detalle = []
        for idx, paso in enumerate(traza_acciones, start=1):
            id_regla = paso["id_regla"]
            meta = CATALOGO_METADATOS_REGLAS[id_regla]
            detalle.append({
                "paso": idx,
                "id_regla": id_regla,
                "id_clausula": meta["id_clausula"],
                "dimension": meta["dimension"],
                "salience": meta["salience"],
                "accion": paso["accion"],
                "fundamento_legal": meta["fundamento_legal"]
            })
        return detalle

    @classmethod
    def ejecutar_dictamen(cls, payload: dict) -> dict:
        id_caso, origen_dato, tiempo_humano_seg, billete_fact = ValidadorEsquemaEntrada.validar_payload(payload)

        motor = MotorDictamenBanxico()
        motor.reset()
        motor.declare(billete_fact)

        t0 = time.perf_counter()
        motor.run()
        latencia_motor_ms = round((time.perf_counter() - t0) * 1000.0, 3)

        resultado = motor.obtener_resultado()
        dictamen_final = resultado["dictamen_final"]
        disp_info = DISPOSICIONES_OPERATIVAS[dictamen_final]

        return {
            "estado_http": "OK",
            "id_caso": id_caso,
            "origen_dato": origen_dato,
            "dictamen": {
                "autenticidad": resultado["autenticidad"],
                "conservacion_valor": resultado["conservacion_valor"],
                "aptitud_circular": resultado["aptitud_circular"],
                "dictamen_final": dictamen_final,
                "disposicion_operativa": disp_info["disposicion"],
                "codigo_color_ui": disp_info["codigo_color_ui"]
            },
            "trazabilidad_xai": {
                "version_normativa": VERSION_NORMATIVA_ACTUAL,
                "fecha_vigencia": FECHA_VIGENCIA_ACTUAL,
                "reglas_activadas": resultado["reglas_activadas"],
                "detalle_inferencia": cls.construir_explicacion_xai(resultado["traza_acciones"])
            },
            "telemetria": {
                "latencia_motor_ms": latencia_motor_ms,
                "tiempo_humano_seg": tiempo_humano_seg
            }
        }
