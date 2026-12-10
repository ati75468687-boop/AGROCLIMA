import os
from google import genai


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):

    """Consulta a la API de Gemini para obtener una acción correctiva en campo."""

    clave_api = os.environ.get("GEMINI_API_KEY")

    if not clave_api:
        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."

    try:
        cliente_ia = genai.Client(api_key=clave_api)

        prompt = (
            f"Actúa como un ingeniero agrónomo especialista en exportación "
            f"de arándanos en Lambayeque, Perú.\n\n"

            f"Reglas estrictas de planta (NO las cuestiones): "
            f"<4.0°C es CONGELAMIENTO; "
            f"4.0°C-6.0°C es ÓPTIMO; "
            f">6.0°C es DESCOMPOSICIÓN.\n\n"

            f"Datos registrados:\n"
            f"Lote: {lote}\n"
            f"Temperatura: {temperatura}°C\n"
            f"Humedad: {humedad}%\n"
            f"Estado reportado: {estado_alerta}\n\n"

            f"Aceptando el estado reportado como válido, "
            f"indica en exactamente 2 líneas qué acción inmediata debe tomar el operario."
        )

        respuesta = cliente_ia.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return respuesta.text.strip()

    except Exception as error:
        return f"No se pudo conectar con el servicio de IA: {str(error)}"