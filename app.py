import os

from flask import Flask, request, jsonify

from flask_cors import CORS

from dotenv import load_dotenv

from modelo_sensor import LecturaSensor

from servicio_ia import generar_recomendacion_agronomica


load_dotenv()


servidor_web = Flask(__name__)

# Permite que la pagina web HTML consuma esta API sin bloqueos de seguridad del navegador

CORS(servidor_web)


historial_lecturas = []


@servidor_web.route('/', methods=['GET'])

def ruta_principal():
<<<<<<< HEAD
    return jsonify({
        "empresa": nombre_empresa,
        "estado": "Servicio Operativo",
        "modo": modo_sistema
    }), 200
=======

    return jsonify({

        "servicio": os.environ.get("NOMBRE_EMPRESA", "AgroClima IA"),

        "modo": os.environ.get("MODO_SISTEMA", "LOCAL")

    }), 200

>>>>>>> 32af232 (Integra trazabilidad Blockchain SHA-256)

@servidor_web.route('/telemetria', methods=['GET'])

def consultar_telemetria():

    return jsonify(historial_lecturas), 200


@servidor_web.route('/telemetria', methods=['POST'])

def registrar_telemetria():

    datos = request.get_json()

    if not datos or 'temperatura' not in datos or 'humedad' not in datos:

        return jsonify({"error": "Datos incompletos"}), 400


    try:

        lectura = LecturaSensor(

            identificador_lote=datos.get("lote", "LOTE-OLMOS-01"),

            valor_temperatura=datos["temperatura"],

            valor_humedad=datos["humedad"]

        )

        resultado_sensor = lectura.convertir_a_diccionario()


        # Llamada al servicio de Inteligencia Artificial (Gemini API)

        consejo_ia = generar_recomendacion_agronomica(

            lote=resultado_sensor["identificador_lote"],

            temperatura=resultado_sensor["temperatura"],

            humedad=resultado_sensor["humedad"],

            estado_alerta=resultado_sensor["estado"]

        )

        resultado_sensor["recomendacion_ia"] = consejo_ia


        historial_lecturas.append(resultado_sensor)


        return jsonify({

            "mensaje": "Lectura procesada con Inteligencia Artificial",

            "datos_guardados": resultado_sensor

        }), 201


    except (ValueError, TypeError):

        return jsonify({"error": "Valores numericos invalidos"}), 400


if __name__ == '__main__':

    puerto = int(os.environ.get("PORT", os.environ.get("PUERTO_LOCAL", 5000)))

    servidor_web.run(debug=True, port=puerto)

    import os

from flask import Flask, request, jsonify

from flask_cors import CORS

from dotenv import load_dotenv

from modelo_sensor import LecturaSensor

from servicio_ia import generar_recomendacion_agronomica

from blockchain_agro import CadenaTrazabilidad


load_dotenv()


servidor_web = Flask(__name__)

# Permite que la pagina web HTML consuma esta API sin bloqueos de seguridad del navegador

CORS(servidor_web)


historial_lecturas = []

cadena_trazabilidad = CadenaTrazabilidad()


@servidor_web.route('/', methods=['GET'])

def ruta_principal():

    return jsonify({

        "servicio": os.environ.get("NOMBRE_EMPRESA", "AgroClima IA"),

        "modo": os.environ.get("MODO_SISTEMA", "LOCAL")

    }), 200


@servidor_web.route('/telemetria', methods=['GET'])

def consultar_telemetria():

    return jsonify(historial_lecturas), 200


@servidor_web.route('/telemetria', methods=['POST'])

def registrar_telemetria():

    datos = request.get_json()

    if not datos or 'temperatura' not in datos or 'humedad' not in datos:

        return jsonify({"error": "Datos incompletos"}), 400


    try:

        lectura = LecturaSensor(

            identificador_lote=datos.get("lote", "LOTE-OLMOS-01"),

            valor_temperatura=datos["temperatura"],

            valor_humedad=datos["humedad"]

        )

        resultado_sensor = lectura.convertir_a_diccionario()


        # Llamada al servicio de Inteligencia Artificial (Gemini API)

        consejo_ia = generar_recomendacion_agronomica(

            lote=resultado_sensor["identificador_lote"],

            temperatura=resultado_sensor["temperatura"],

            humedad=resultado_sensor["humedad"],

            estado_alerta=resultado_sensor["estado"]

        )

        resultado_sensor["recomendacion_ia"] = consejo_ia


        # Registro inmutable en Blockchain (usando una copia para no alterar el hash)

        bloque = cadena_trazabilidad.registrar_bloque(resultado_sensor.copy())

        resultado_sensor["hash_bloque"] = bloque.hash_actual


        historial_lecturas.append(resultado_sensor)


        return jsonify({

            "mensaje": "Lectura procesada con IA y sellada en Blockchain",

            "datos_guardados": resultado_sensor

        }), 201


    except (ValueError, TypeError):

        return jsonify({"error": "Valores numericos invalidos"}), 400


@servidor_web.route('/auditoria', methods=['GET'])

def auditar_blockchain():

    es_valida, detalle = cadena_trazabilidad.verificar_integridad()

    bloques_exportados = [

        {

            "indice": b.indice,

            "timestamp": b.marca_tiempo,

            "hash_anterior": b.hash_anterior,

            "hash_actual": b.hash_actual,

            "datos": b.datos_lectura

        }

        for b in cadena_trazabilidad.cadena

    ]

    return jsonify({

        "integridad_verificada": es_valida,

        "estado_auditoria": detalle,

        "total_bloques": len(bloques_exportados),

        "blockchain": bloques_exportados

    }), 200


if __name__ == '__main__':

    puerto = int(os.environ.get("PORT", os.environ.get("PUERTO_LOCAL", 5000)))

    servidor_web.run(debug=True, port=puerto)