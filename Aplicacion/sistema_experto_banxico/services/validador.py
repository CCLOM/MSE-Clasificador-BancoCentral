from engine.hechos import BilleteFact


class ErrorValidacionEsquema(ValueError):
    """Excepción de dominio lanzada ante datos nulos, fuera de rango o físicamente contradictorios."""
    pass


class ValidadorEsquemaEntrada:
    DOMINIOS_CERRADOS = {
        "causal_autenticidad": {"Ninguna", "Ausencia_Seguridad", "Falsificacion_Evidente", "Alteracion_Denominacion"},
        "familia_monetaria": {"B", "C", "D", "D1", "F", "G"},
        "tipo_cinta": {"Ninguna", "Transparente", "Opaca"},
        "tipo_mensaje": {"Ninguno", "Politico", "Religioso", "Comercial"}
    }

    CAMPOS_OBLIGATORIOS = (
        "sospecha_falsedad", "causal_autenticidad", "familia_monetaria",
        "tipo_cinta", "union_piezas_distintas", "tipo_mensaje",
        "area_faltante_cm2", "una_sola_pieza", "porcentaje_superficie",
        "suciedad_excesiva", "despintado_severo"
    )

    @classmethod
    def validar_payload(cls, payload: dict) -> tuple[str, str, float, BilleteFact]:
        if not isinstance(payload, dict) or "atributos_billete" not in payload:
            raise ErrorValidacionEsquema("El cuerpo JSON debe contener la clave 'atributos_billete'.")

        id_caso = str(payload.get("id_caso", "SIN-ID")).strip() or "SIN-ID"
        origen_dato = str(payload.get("origen_dato", "SINTETICO")).strip().upper()
        if origen_dato not in {"SINTETICO", "REAL"}:
            raise ErrorValidacionEsquema("El campo 'origen_dato' debe ser 'SINTETICO' o 'REAL' (RES-03).")

        try:
            tiempo_humano_seg = float(payload.get("tiempo_humano_seg", 0.0))
            if tiempo_humano_seg < 0.0:
                raise ValueError()
        except (TypeError, ValueError):
            raise ErrorValidacionEsquema("El campo 'tiempo_humano_seg' debe ser un número decimal >= 0.0.")

        attrs = payload["atributos_billete"]
        if not isinstance(attrs, dict):
            raise ErrorValidacionEsquema("'atributos_billete' debe ser un objeto JSON válido.")

        # RI-01: Completitud obligatoria
        for campo in cls.CAMPOS_OBLIGATORIOS:
            if campo not in attrs or attrs[campo] is None or attrs[campo] == "":
                raise ErrorValidacionEsquema(f"RI-01: El campo obligatorio '{campo}' está ausente o nulo.")

        # Validación de tipos booleanos estrictos
        campos_bool = ("sospecha_falsedad", "union_piezas_distintas", "una_sola_pieza",
                       "suciedad_excesiva", "despintado_severo")
        for cb in campos_bool:
            if not isinstance(attrs[cb], bool):
                raise ErrorValidacionEsquema(f"El campo '{cb}' debe ser booleano (true/false).")

        # Validación de dominios categóricos cerrados
        for cc, dominio in cls.DOMINIOS_CERRADOS.items():
            if attrs[cc] not in dominio:
                raise ErrorValidacionEsquema(f"Valor inválido '{attrs[cc]}' en '{cc}'. Permitidos: {sorted(dominio)}")

        # Validación numérica y RI-03 (rangos geométricos)
        try:
            area = float(attrs["area_faltante_cm2"])
            sup = float(attrs["porcentaje_superficie"])
        except (TypeError, ValueError):
            raise ErrorValidacionEsquema("'area_faltante_cm2' y 'porcentaje_superficie' deben ser numéricos.")

        if not (0.0 <= area <= 120.0):
            raise ErrorValidacionEsquema("RI-03: 'area_faltante_cm2' debe estar en el rango [0.00, 120.00].")
        if not (0.0 <= sup <= 100.0):
            raise ErrorValidacionEsquema("RI-03: 'porcentaje_superficie' debe estar en el rango [0.0, 100.0].")

        # RI-02: Coherencia de causal de autenticidad
        if not attrs["sospecha_falsedad"] and attrs["causal_autenticidad"] != "Ninguna":
            raise ErrorValidacionEsquema("RI-02: Si 'sospecha_falsedad' es False, 'causal_autenticidad' debe ser 'Ninguna'.")
        if attrs["sospecha_falsedad"] and attrs["causal_autenticidad"] == "Ninguna":
            raise ErrorValidacionEsquema("RI-02: Si 'sospecha_falsedad' es True, debe especificarse una causal válida.")

        # RI-04: Consistencia entre área faltante y superficie remanente
        if area == 0.0 and (not attrs["una_sola_pieza"] or sup != 100.0):
            raise ErrorValidacionEsquema("RI-04: Si 'area_faltante_cm2' es 0.0, 'una_sola_pieza' debe ser True y 'porcentaje_superficie' 100.0.")

        hecho = BilleteFact(
            sospecha_falsedad=attrs["sospecha_falsedad"],
            causal_autenticidad=attrs["causal_autenticidad"],
            familia_monetaria=attrs["familia_monetaria"],
            tipo_cinta=attrs["tipo_cinta"],
            union_piezas_distintas=attrs["union_piezas_distintas"],
            tipo_mensaje=attrs["tipo_mensaje"],
            area_faltante_cm2=round(area, 4),
            una_sola_pieza=attrs["una_sola_pieza"],
            porcentaje_superficie=round(sup, 4),
            suciedad_excesiva=attrs["suciedad_excesiva"],
            despintado_severo=attrs["despintado_severo"]
        )
        return id_caso, origen_dato, round(tiempo_humano_seg, 2), hecho
