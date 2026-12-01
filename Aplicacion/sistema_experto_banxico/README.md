# Micro-Sistema Experto: Calificación Normativa de Billetes (Circular 3/2025 Banxico)

Prototipo funcional (`v4.0`) basado en motor simbólico de encadenamiento hacia adelante **RETE (`experta`)**, arquitectura desacoplada en tres capas (`Flask` + Base de Conocimientos versionada + Interfaz Web progresiva) y trazabilidad explicable (**XAI**).

## Estructura del Proyecto

```text
sistema_experto_banxico/
├── app.py                          # Servidor local Flask y endpoints REST
├── requirements.txt                # Dependencias fijadas
├── README.md                       # Guía de instalación, pruebas y operación
├── data/
│   └── Dataset_Casos_Sinteticos_Frontera.csv  # 50 casos sintéticos verificados (SINTETICO)
├── engine/
│   ├── __init__.py
│   ├── hechos.py                   # BilleteFact, ConservaValorCompletoFact y parche Python >= 3.10
│   └── motor_rete.py               # MotorDictamenBanxico (salience, traza XAI y halt)
├── knowledge_base/                 # Módulo aislado de reglas y metadatos normativos (RNF-02)
│   ├── __init__.py
│   ├── metadata_normativa.py       # Citas legales, disposiciones y vigencia (Circ-3-2025-v1.0)
│   └── reglas_circ_3_2025.py       # 22 producciones declarativas @Rule (RN-01 a RN-22)
├── services/
│   ├── __init__.py
│   ├── validador.py                # Reglas de integridad de entrada (RI-01 a RI-05)
│   ├── dictaminacion_service.py    # Orquestador XAI y perfilado de latencia (perf_counter)
│   └── sesion_telemetry.py         # Bitácora volátil en RAM y exportación CSV UTF-8 (RF-06)
├── static/
│   ├── css/semaforo.css            # Estilos para los 5 estados terminales (RNF-03)
│   └── js/evaluador.js             # Captura por bloques, cronómetro cliente y fetch API
├── templates/
│   └── index.html                  # Interfaz web local de evaluación y explicabilidad
└── tests/
    ├── __init__.py
    └── test_verificacion_motor.py  # Suite automatizada pytest (TC-01 a TC-09 y 50 casos)
```

## Instalacion y Ejecución Local

1. **Crear y activar entorno virtual aislado:**
   - **Windows (PowerShell):**
     ```powershell
     py -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```

2. **Instalar dependencias:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Ejecutar la suite de pruebas automatizadas (`TC-01` a `TC-09`):**
   ```bash
   pytest -v tests/test_verificacion_motor.py
   ```

4. **Iniciar la aplicacion web local:**
   ```bash
   py app.py
   ```
   Abrir en el navegador: `http://127.0.0.1:5000`

## Notas de Operación Experimental (`ADR-04`)
- La bitácora de evaluaciones se almacena en memoria RAM durante la sesión activa para operar sin motores de base de datos externos (`RES-02`, `CON-04`).
- Antes de cerrar el servidor o cambiar de participante, pulse **Exportar Bitácora CSV** en la barra superior para descargar el archivo `bitacora_banxico_<id_sesion>.csv`.
