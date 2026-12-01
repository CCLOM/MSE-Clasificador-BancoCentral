import csv
import io
import uuid


class GestorSesionExperimental:
    """Bitácora volátil en memoria RAM con serialización CSV UTF-8 (ADR-04, RF-06)."""

    ENCABEZADOS_CSV = [
        "id_sesion", "id_caso", "origen_dato", "tiempo_humano_seg",
        "latencia_motor_ms", "autenticidad", "conservacion_valor",
        "aptitud_circular", "dictamen_emitido", "reglas_activadas",
        "version_normativa"
    ]

    def __init__(self):
        self.id_sesion = str(uuid.uuid4())
        self.registros_evaluacion: list[dict] = []

    def agregar_registro(self, respuesta_dictamen: dict) -> None:
        dic = respuesta_dictamen["dictamen"]
        xai = respuesta_dictamen["trazabilidad_xai"]
        tel = respuesta_dictamen["telemetria"]
        self.registros_evaluacion.append({
            "id_sesion": self.id_sesion,
            "id_caso": respuesta_dictamen["id_caso"],
            "origen_dato": respuesta_dictamen["origen_dato"],
            "tiempo_humano_seg": tel["tiempo_humano_seg"],
            "latencia_motor_ms": tel["latencia_motor_ms"],
            "autenticidad": dic["autenticidad"],
            "conservacion_valor": dic["conservacion_valor"],
            "aptitud_circular": dic["aptitud_circular"],
            "dictamen_emitido": dic["dictamen_final"],
            "reglas_activadas": ";".join(xai["reglas_activadas"]),
            "version_normativa": xai["version_normativa"]
        })

    def generar_csv(self) -> str:
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=self.ENCABEZADOS_CSV)
        writer.writeheader()
        writer.writerows(self.registros_evaluacion)
        return buffer.getvalue()

    def limpiar_sesion(self) -> None:
        self.id_sesion = str(uuid.uuid4())
        self.registros_evaluacion.clear()
