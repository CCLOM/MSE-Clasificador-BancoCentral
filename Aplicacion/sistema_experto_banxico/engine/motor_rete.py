from experta import KnowledgeEngine
from knowledge_base.reglas_circ_3_2025 import BaseConocimientosCirc3_2025


class MotorDictamenBanxico(BaseConocimientosCirc3_2025, KnowledgeEngine):
    """Motor de encadenamiento hacia adelante (RETE) con trazabilidad XAI y halt() determinista."""

    def __init__(self):
        super().__init__()
        self.autenticidad = None
        self.conservacion_valor = None
        self.aptitud_circular = None
        self.dictamen_final = None
        self.reglas_activadas = []
        self.traza_acciones = []

    def registrar_disparo(self, id_regla: str, accion_desc: str) -> None:
        self.reglas_activadas.append(id_regla)
        self.traza_acciones.append({"id_regla": id_regla, "accion": accion_desc})

    def emitir_terminal(self, id_regla: str, aut: str, val: str, apt: str, dictamen: str) -> None:
        self.autenticidad = aut
        self.conservacion_valor = val
        self.aptitud_circular = apt
        self.dictamen_final = dictamen
        self.registrar_disparo(id_regla, f"Emite dictamen terminal {dictamen} e invoca halt()")
        self.halt()

    def obtener_resultado(self) -> dict:
        if self.dictamen_final is None:
            raise RuntimeError("El motor RETE finalizó sin alcanzar un estado terminal válido.")
        return {
            "autenticidad": self.autenticidad,
            "conservacion_valor": self.conservacion_valor,
            "aptitud_circular": self.aptitud_circular,
            "dictamen_final": self.dictamen_final,
            "reglas_activadas": list(self.reglas_activadas),
            "traza_acciones": list(self.traza_acciones)
        }
