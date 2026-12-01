VERSION_NORMATIVA_ACTUAL = "Circ-3-2025-v1.0"
FECHA_VIGENCIA_ACTUAL = "2025-03-01"

DISPOSICIONES_OPERATIVAS = {
    "PPF": {
        "disposicion": "Retención sin valor, emisión de recibo y envío a análisis pericial del Banco de México.",
        "codigo_color_ui": "PURPURA"
    },
    "SIN_VALOR": {
        "disposicion": "Destrucción sin canje por causal de nulidad patrimonial o superficie remanente insuficiente (<= 50%).",
        "codigo_color_ui": "ROJO"
    },
    "CANJEABLE": {
        "disposicion": "Canje de fracción con valor (> 50% en una sola pieza) y retiro inmediato de circulación.",
        "codigo_color_ui": "AMARILLO"
    },
    "NO_APTO": {
        "disposicion": "Canje por billete apto y envío a destrucción por familia en proceso de retiro o desgaste severo.",
        "codigo_color_ui": "NARANJA"
    },
    "APTO": {
        "disposicion": "Pieza vigente y en buen estado físico; apta para regresar a circulación.",
        "codigo_color_ui": "VERDE"
    }
}

CATALOGO_METADATOS_REGLAS = {
    "RN-01": {"id_clausula": "CL-01", "dimension": "Autenticidad", "salience": 100, "fundamento_legal": "Circular 3/2025, Título IV (Ausencia de elementos de seguridad)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-02": {"id_clausula": "CL-02", "dimension": "Autenticidad", "salience": 100, "fundamento_legal": "Circular 3/2025, Título IV (Falsificación evidente)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-03": {"id_clausula": "CL-03", "dimension": "Autenticidad", "salience": 100, "fundamento_legal": "Circular 3/2025, Título IV (Alteración de denominación)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-04": {"id_clausula": "CL-04", "dimension": "Conservación del Valor (Nulidad)", "salience": 80, "fundamento_legal": "Guía FAQ Billetes Maltratados (Reparación con cinta opaca)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-05": {"id_clausula": "CL-05", "dimension": "Conservación del Valor (Nulidad)", "salience": 80, "fundamento_legal": "Reglas para la calificación de fracciones de billetes, Regla 4.ª", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-06": {"id_clausula": "CL-06", "dimension": "Conservación del Valor (Nulidad)", "salience": 80, "fundamento_legal": "Circular 3/2025 (Mensajes de carácter político)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-07": {"id_clausula": "CL-07", "dimension": "Conservación del Valor (Nulidad)", "salience": 80, "fundamento_legal": "Circular 3/2025 (Mensajes de carácter religioso)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-08": {"id_clausula": "CL-08", "dimension": "Conservación del Valor (Nulidad)", "salience": 80, "fundamento_legal": "Circular 3/2025 (Mensajes de carácter comercial)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-09": {"id_clausula": "CL-09", "dimension": "Conservación del Valor (Geometría)", "salience": 60, "fundamento_legal": "Reglas para la calificación de fracciones de billetes, Reglas 1.ª y 2.ª (< 6.16 cm²)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-10": {"id_clausula": "CL-10", "dimension": "Conservación del Valor (Geometría)", "salience": 60, "fundamento_legal": "Reglas para la calificación de fracciones de billetes, Reglas 1.ª y 2.ª (frontera 6.16 cm²)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-11": {"id_clausula": "CL-11", "dimension": "Conservación del Valor (Fracciones)", "salience": 60, "fundamento_legal": "Reglas para la calificación de fracciones de billetes, Regla 3.ª (múltiples piezas)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-12": {"id_clausula": "CL-12", "dimension": "Conservación del Valor (Fracciones)", "salience": 60, "fundamento_legal": "Reglas para la calificación de fracciones de billetes, Regla 3.ª (superficie < 50%)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-13": {"id_clausula": "CL-13", "dimension": "Conservación del Valor (Fracciones)", "salience": 60, "fundamento_legal": "Reglas para la calificación de fracciones de billetes, Regla 3.ª (frontera 50.0%)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-14": {"id_clausula": "CL-14", "dimension": "Conservación del Valor (Fracciones)", "salience": 60, "fundamento_legal": "Reglas para la calificación de fracciones de billetes, Regla 3.ª (> 50% en una pieza)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-15": {"id_clausula": "CL-15", "dimension": "Aptitud para Circular (Retiro)", "salience": 40, "fundamento_legal": "Circular 3/2025 (Familias en proceso de retiro: Familia B)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-16": {"id_clausula": "CL-16", "dimension": "Aptitud para Circular (Retiro)", "salience": 40, "fundamento_legal": "Circular 3/2025 (Familias en proceso de retiro: Familia C)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-17": {"id_clausula": "CL-17", "dimension": "Aptitud para Circular (Retiro)", "salience": 40, "fundamento_legal": "Circular 3/2025 (Familias en proceso de retiro: Familia D)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-18": {"id_clausula": "CL-18", "dimension": "Aptitud para Circular (Retiro)", "salience": 40, "fundamento_legal": "Circular 3/2025 (Familias en proceso de retiro: Familia D1)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-19": {"id_clausula": "CL-19", "dimension": "Aptitud para Circular (Retiro)", "salience": 40, "fundamento_legal": "Circular 3/2025 (Familias en proceso de retiro: Familia F)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-20": {"id_clausula": "CL-20", "dimension": "Aptitud para Circular (Desgaste)", "salience": 20, "fundamento_legal": "Muestrario / Abanico de Selección Banxico (Suciedad excesiva)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-21": {"id_clausula": "CL-21", "dimension": "Aptitud para Circular (Desgaste)", "salience": 20, "fundamento_legal": "Muestrario / Abanico de Selección Banxico (Despintado severo)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL},
    "RN-22": {"id_clausula": "CL-22", "dimension": "Aptitud para Circular (Normal)", "salience": 20, "fundamento_legal": "Circular 3/2025 y Muestrario Banxico (Pieza vigente apta para recirculación)", "version_normativa": VERSION_NORMATIVA_ACTUAL, "fecha_vigencia": FECHA_VIGENCIA_ACTUAL}
}
