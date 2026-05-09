import asyncio
from agent_logic import fetch_and_analyze_news
from audio_engine import create_audio, mix_with_music

# Definimos la función principal como asíncrona
async def run_agent():
    print("--- NewsVibe Agent Iniciando ---")
    city = "Tonalá, Jalisco"
    topic = "Tecnología y Empleo"
    
    # 1. RAZONAMIENTO: El agente planea y ejecuta el reporte
    print("Analizando noticias...")
    report = fetch_and_analyze_news(city, topic)
    print("\nResumen Generado:\n")
    print(report)
    
    # 2. ACCIÓN (Multimedia): Convertir a audio
    print("\nGenerando reporte de audio...")
    await create_audio(report, "voice_temp.mp3")
    
    # 3. ACCIÓN (Mezcla inteligente): 
    # Ya no pasamos la ruta de la música fija, pasamos el 'report'
    # para que la función decida cuál es la mejor pista.
    print("Mezclando música inteligente basada en el contenido...")
    mix_with_music("voice_temp.mp3", report) 
    
    print("\n¡Reporte finalizado! Archivo guardado como 'final_news_report.mp3'")

if __name__ == "__main__":
    # Ejecutamos el orquestador
    asyncio.run(run_agent())