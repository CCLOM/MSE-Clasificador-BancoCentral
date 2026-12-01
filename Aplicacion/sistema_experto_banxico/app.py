from flask import Flask, jsonify, render_template, request, Response
from knowledge_base.metadata_normativa import (
    CATALOGO_METADATOS_REGLAS,
    VERSION_NORMATIVA_ACTUAL,
    FECHA_VIGENCIA_ACTUAL
)
from services.dictaminacion_service import ServicioDictaminacion
from services.sesion_telemetry import GestorSesionExperimental
from services.validador import ErrorValidacionEsquema

app = Flask(__name__)
gestor_sesion = GestorSesionExperimental()


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", version_normativa=VERSION_NORMATIVA_ACTUAL)


@app.route("/api/v1/dictaminar", methods=["POST"])
def post_dictaminar():
    try:
        payload = request.get_json(force=True, silent=False)
        respuesta = ServicioDictaminacion.ejecutar_dictamen(payload)
        gestor_sesion.agregar_registro(respuesta)
        respuesta["total_registros_sesion"] = len(gestor_sesion.registros_evaluacion)
        return jsonify(respuesta), 200
    except ErrorValidacionEsquema as err:
        return jsonify({"estado_http": "ERROR_VALIDACION", "mensaje": str(err)}), 400
    except Exception as exc:
        return jsonify({"estado_http": "ERROR_INTERNO", "mensaje": str(exc)}), 500


@app.route("/api/v1/sesion/exportar-csv", methods=["GET"])
def get_exportar_csv():
    contenido_csv = gestor_sesion.generar_csv()
    nombre_archivo = f"bitacora_banxico_{gestor_sesion.id_sesion[:8]}.csv"
    return Response(
        contenido_csv,
        mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": f"attachment; filename={nombre_archivo}"}
    )


@app.route("/api/v1/sesion/reiniciar", methods=["POST"])
def post_reiniciar_sesion():
    gestor_sesion.limpiar_sesion()
    return jsonify({"estado_http": "OK", "nuevo_id_sesion": gestor_sesion.id_sesion}), 200


@app.route("/api/v1/normativa/metadatos", methods=["GET"])
def get_metadatos_norma():
    return jsonify({
        "version_normativa": VERSION_NORMATIVA_ACTUAL,
        "fecha_vigencia": FECHA_VIGENCIA_ACTUAL,
        "total_reglas": len(CATALOGO_METADATOS_REGLAS),
        "catalogo": CATALOGO_METADATOS_REGLAS
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
