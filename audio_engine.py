import asyncio
import edge_tts
from pydub import AudioSegment
import os

VOICE = "es-MX-JorgeNeural"

# Asegúrate de tener al menos este archivo en tu carpeta assets/
MUSIC_MAPPING = {
    "tech": "assets/tech_beat.mp3",
    "positive": "assets/happy_vibes.mp3",
    "general": "assets/lofi_bg.mp3"
}

async def create_audio(text, output_file="voice_temp.mp3"):
    """Convierte texto a voz."""
    clean_text = text.replace("[MUSIC_CUE: LOFI]", "").strip()
    communicate = edge_tts.Communicate(clean_text, VOICE)
    await communicate.save(output_file)

def select_music_by_vibe(report_text):
    """Elige música basándose en palabras clave."""
    text_lower = report_text.lower()
    if any(word in text_lower for word in ["tecnología", "innovación", "ia", "avance"]):
        return MUSIC_MAPPING["tech"]
    elif any(word in text_lower for word in ["buena", "logro", "mejoría", "éxito"]):
        return MUSIC_MAPPING["positive"]
    else:
        return MUSIC_MAPPING["general"]

def mix_with_music(voice_file, report_text, output_final="final_news_report.mp3"):
    """Mezcla voz y música de forma segura."""
    try:
        music_file = select_music_by_vibe(report_text)
        
        # Si el archivo de música no existe, usamos el general como fallback
        if not os.path.exists(music_file):
            music_file = MUSIC_MAPPING["general"]
            
        # Cargar archivos
        voice = AudioSegment.from_mp3(voice_file)
        bg_music = AudioSegment.from_mp3(music_file)
        
        # Ducking: Bajamos música 20dB
        bg_music = bg_music - 20 
        
        # Ajustamos duración de la música a la de la voz
        bg_music = bg_music[:len(voice)]
        
        # Mezcla y exportación
        final_audio = bg_music.overlay(voice)
        final_audio.export(output_final, format="mp3")
        print(f"Mezcla exitosa usando: {music_file}")
        
    except Exception as e:
        print(f"Error en la mezcla: {e}. Exportando solo voz.")
        # Fallback: exportar solo la voz si la mezcla falla
        voice = AudioSegment.from_mp3(voice_file)
        voice.export(output_final, format="mp3")
        