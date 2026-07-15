 
import os
import sys
import speech_recognition as sr
import pyttsx3
from anthropic import Anthropic
 
 
# ---------------------------------------------------------------------
# CONFIGURACIÓN GENERAL
# ---------------------------------------------------------------------
 
MODELO = "claude-sonnet-4-6"       # Modelo de Claude a utilizar
IDIOMA_RECONOCIMIENTO = "es-ES"    # Idioma para el reconocimiento de voz
VELOCIDAD_VOZ = 175                # Palabras por minuto (ajustable)
FRASES_SALIDA = {"salir", "terminar", "adiós", "adios", "chau", "hasta luego"}
 
# Historial de la conversación (para que la IA tenga contexto)
historial_conversacion = []
 
SYSTEM_PROMPT = (
    "Eres un asistente de voz amigable y conciso. "
    "Responde de forma natural, como en una conversación hablada, "
    "evitando listas largas o formato markdown, ya que tus respuestas "
    "se convertirán a voz. Sé breve pero útil."
)
 
 
# ---------------------------------------------------------------------
# INICIALIZACIÓN DE COMPONENTES
# ---------------------------------------------------------------------
 
def inicializar_cliente_ia():
    """Crea el cliente de la API de Anthropic usando la variable de entorno."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ERROR: No se encontró la variable de entorno ANTHROPIC_API_KEY.")
        print("Configúrala con tu clave de API antes de ejecutar el script.")
        sys.exit(1)
    return Anthropic(api_key=api_key)
 
 
def inicializar_motor_voz():
    """Configura el motor de texto a voz (offline, funciona sin internet)."""
    motor = pyttsx3.init()
    motor.setProperty("rate", VELOCIDAD_VOZ)
 
    # Intentar seleccionar una voz en español si está disponible en el sistema
    voces = motor.getProperty("voices")
    for voz in voces:
        nombre = (voz.name or "").lower()
        idioma = str(getattr(voz, "languages", "")).lower()
        if "spanish" in nombre or "español" in nombre or "es" in idioma:
            motor.setProperty("voice", voz.id)
            break
 
    return motor
 
 
# ---------------------------------------------------------------------
# FUNCIONES PRINCIPALES
# ---------------------------------------------------------------------
 
def escuchar_microfono(reconocedor, microfono):
    """Captura audio del micrófono y lo convierte a texto."""
    with microfono as fuente:
        print("\n🎤 Escuchando... (habla ahora)")
        reconocedor.adjust_for_ambient_noise(fuente, duration=0.5)
        try:
            audio = reconocedor.listen(fuente, timeout=8, phrase_time_limit=15)
        except sr.WaitTimeoutError:
            print("⏱️  No se detectó voz, intenta de nuevo.")
            return None
 
    try:
        texto = reconocedor.recognize_google(audio, language=IDIOMA_RECONOCIMIENTO)
        print(f"🗣️  Tú dijiste: {texto}")
        return texto
    except sr.UnknownValueError:
        print("❌ No entendí lo que dijiste, intenta de nuevo.")
        return None
    except sr.RequestError as e:
        print(f"❌ Error con el servicio de reconocimiento de voz: {e}")
        return None
 
 
def preguntar_a_ia(cliente, texto_usuario):
    """Envía el texto del usuario a Claude y devuelve la respuesta."""
    historial_conversacion.append({"role": "user", "content": texto_usuario})
 
    respuesta = cliente.messages.create(
        model=MODELO,
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=historial_conversacion,
    )
 
    texto_respuesta = respuesta.content[0].text
    historial_conversacion.append({"role": "assistant", "content": texto_respuesta})
    return texto_respuesta
 
 
def hablar(motor, texto):
    """Convierte texto a voz y lo reproduce."""
    print(f"🤖 Asistente: {texto}")
    motor.say(texto)
    motor.runAndWait()
 
 
# ---------------------------------------------------------------------
# BUCLE PRINCIPAL
# ---------------------------------------------------------------------
 
def main():
    print("=" * 60)
    print(" ASISTENTE DE VOZ CON IA (Claude)")
    print("=" * 60)
 
    cliente_ia = inicializar_cliente_ia()
    motor_voz = inicializar_motor_voz()
    reconocedor = sr.Recognizer()
 
    try:
        microfono = sr.Microphone()
    except OSError as e:
        print(f"ERROR: No se pudo acceder al micrófono: {e}")
        sys.exit(1)
 
    hablar(motor_voz, "Hola, soy tu asistente. ¿En qué puedo ayudarte?")
 
    while True:
        texto_usuario = escuchar_microfono(reconocedor, microfono)
 
        if texto_usuario is None:
            continue
 
        if texto_usuario.strip().lower() in FRASES_SALIDA:
            hablar(motor_voz, "¡Hasta luego! Que tengas un buen día.")
            break
 
        try:
            respuesta_ia = preguntar_a_ia(cliente_ia, texto_usuario)
            hablar(motor_voz, respuesta_ia)
        except Exception as e:
            print(f"❌ Error al consultar la IA: {e}")
            hablar(motor_voz, "Lo siento, tuve un problema para procesar tu solicitud.")
 
 
if __name__ == "__main__":
    main()
 