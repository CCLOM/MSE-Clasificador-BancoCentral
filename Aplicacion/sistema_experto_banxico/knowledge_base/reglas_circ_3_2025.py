from experta import Rule, P
from engine.hechos import BilleteFact, ConservaValorCompletoFact


class BaseConocimientosCirc3_2025:
    """Base declarativa desacoplada con las 22 producciones normativas (RN-01 a RN-22)."""

    # --- ESTRATO 1: AUTENTICIDAD (salience = 100) ---
    @Rule(BilleteFact(sospecha_falsedad=True, causal_autenticidad="Ausencia_Seguridad"), salience=100)
    def rn_01_ausencia_seguridad(self):
        self.emitir_terminal("RN-01", "Presuntamente_Falso", "No_Aplica", "No_Aplica", "PPF")

    @Rule(BilleteFact(sospecha_falsedad=True, causal_autenticidad="Falsificacion_Evidente"), salience=100)
    def rn_02_falsificacion_evidente(self):
        self.emitir_terminal("RN-02", "Presuntamente_Falso", "No_Aplica", "No_Aplica", "PPF")

    @Rule(BilleteFact(sospecha_falsedad=True, causal_autenticidad="Alteracion_Denominacion"), salience=100)
    def rn_03_alteracion_denominacion(self):
        self.emitir_terminal("RN-03", "Presuntamente_Falso", "No_Aplica", "No_Aplica", "PPF")

    # --- ESTRATO 2: CAUSALES ABSOLUTAS DE NULIDAD (salience = 80) ---
    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta="Opaca"), salience=80)
    def rn_04_cinta_opaca(self):
        self.emitir_terminal("RN-04", "Autentico", "Sin_Valor", "No_Apto", "SIN_VALOR")

    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=True), salience=80)
    def rn_05_union_piezas_distintas(self):
        self.emitir_terminal("RN-05", "Autentico", "Sin_Valor", "No_Apto", "SIN_VALOR")

    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=False, tipo_mensaje="Politico"), salience=80)
    def rn_06_mensaje_politico(self):
        self.emitir_terminal("RN-06", "Autentico", "Sin_Valor", "No_Apto", "SIN_VALOR")

    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=False, tipo_mensaje="Religioso"), salience=80)
    def rn_07_mensaje_religioso(self):
        self.emitir_terminal("RN-07", "Autentico", "Sin_Valor", "No_Apto", "SIN_VALOR")

    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=False, tipo_mensaje="Comercial"), salience=80)
    def rn_08_mensaje_comercial(self):
        self.emitir_terminal("RN-08", "Autentico", "Sin_Valor", "No_Apto", "SIN_VALOR")

    # --- ESTRATO 3: INTEGRIDAD GEOMÉTRICA Y FRACCIONES (salience = 60) ---
    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=False, tipo_mensaje="Ninguno",
                      area_faltante_cm2=P(lambda a: a < 6.16)), salience=60)
    def rn_09_area_menor_umbral(self):
        self.registrar_disparo("RN-09", "Aserta hecho intermedio ConservaValorCompleto = True (< 6.16 cm²)")
        self.declare(ConservaValorCompletoFact(valido=True))

    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=False, tipo_mensaje="Ninguno",
                      area_faltante_cm2=P(lambda a: a == 6.16)), salience=60)
    def rn_10_area_frontera_exacta(self):
        self.registrar_disparo("RN-10", "Aserta hecho intermedio ConservaValorCompleto = True (frontera 6.16 cm²)")
        self.declare(ConservaValorCompletoFact(valido=True))

    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=False, tipo_mensaje="Ninguno",
                      area_faltante_cm2=P(lambda a: a > 6.16), una_sola_pieza=False), salience=60)
    def rn_11_fraccion_multiples_piezas(self):
        self.emitir_terminal("RN-11", "Autentico", "Sin_Valor", "No_Apto", "SIN_VALOR")

    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=False, tipo_mensaje="Ninguno",
                      area_faltante_cm2=P(lambda a: a > 6.16), una_sola_pieza=True,
                      porcentaje_superficie=P(lambda s: s < 50.0)), salience=60)
    def rn_12_fraccion_menor_50(self):
        self.emitir_terminal("RN-12", "Autentico", "Sin_Valor", "No_Apto", "SIN_VALOR")

    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=False, tipo_mensaje="Ninguno",
                      area_faltante_cm2=P(lambda a: a > 6.16), una_sola_pieza=True,
                      porcentaje_superficie=P(lambda s: s == 50.0)), salience=60)
    def rn_13_fraccion_frontera_50(self):
        self.emitir_terminal("RN-13", "Autentico", "Sin_Valor", "No_Apto", "SIN_VALOR")

    @Rule(BilleteFact(sospecha_falsedad=False, tipo_cinta=P(lambda c: c != "Opaca"),
                      union_piezas_distintas=False, tipo_mensaje="Ninguno",
                      area_faltante_cm2=P(lambda a: a > 6.16), una_sola_pieza=True,
                      porcentaje_superficie=P(lambda s: s > 50.0)), salience=60)
    def rn_14_fraccion_canjeable(self):
        self.emitir_terminal("RN-14", "Autentico", "Conserva_Valor", "No_Apto", "CANJEABLE")

    # --- ESTRATO 4: VIGENCIA DE FAMILIA MONETARIA (salience = 40) ---
    @Rule(ConservaValorCompletoFact(valido=True), BilleteFact(familia_monetaria="B"), salience=40)
    def rn_15_retiro_familia_b(self):
        self.emitir_terminal("RN-15", "Autentico", "Conserva_Valor", "No_Apto", "NO_APTO")

    @Rule(ConservaValorCompletoFact(valido=True), BilleteFact(familia_monetaria="C"), salience=40)
    def rn_16_retiro_familia_c(self):
        self.emitir_terminal("RN-16", "Autentico", "Conserva_Valor", "No_Apto", "NO_APTO")

    @Rule(ConservaValorCompletoFact(valido=True), BilleteFact(familia_monetaria="D"), salience=40)
    def rn_17_retiro_familia_d(self):
        self.emitir_terminal("RN-17", "Autentico", "Conserva_Valor", "No_Apto", "NO_APTO")

    @Rule(ConservaValorCompletoFact(valido=True), BilleteFact(familia_monetaria="D1"), salience=40)
    def rn_18_retiro_familia_d1(self):
        self.emitir_terminal("RN-18", "Autentico", "Conserva_Valor", "No_Apto", "NO_APTO")

    @Rule(ConservaValorCompletoFact(valido=True), BilleteFact(familia_monetaria="F"), salience=40)
    def rn_19_retiro_familia_f(self):
        self.emitir_terminal("RN-19", "Autentico", "Conserva_Valor", "No_Apto", "NO_APTO")

    # --- ESTRATO 5: DETERIORO FÍSICO EN FAMILIA VIGENTE G (salience = 20) ---
    @Rule(ConservaValorCompletoFact(valido=True),
          BilleteFact(familia_monetaria="G", suciedad_excesiva=True), salience=20)
    def rn_20_suciedad_excesiva(self):
        self.emitir_terminal("RN-20", "Autentico", "Conserva_Valor", "No_Apto", "NO_APTO")

    @Rule(ConservaValorCompletoFact(valido=True),
          BilleteFact(familia_monetaria="G", suciedad_excesiva=False, despintado_severo=True), salience=20)
    def rn_21_despintado_severo(self):
        self.emitir_terminal("RN-21", "Autentico", "Conserva_Valor", "No_Apto", "NO_APTO")

    @Rule(ConservaValorCompletoFact(valido=True),
          BilleteFact(familia_monetaria="G", suciedad_excesiva=False, despintado_severo=False), salience=20)
    def rn_22_pieza_apta(self):
        self.emitir_terminal("RN-22", "Autentico", "Conserva_Valor", "Apto", "APTO")
