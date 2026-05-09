import streamlit as st
import asyncio
from agent_logic import fetch_and_analyze_news
from audio_engine import create_audio, mix_with_music
import os

st.title("🤖 NewsVibe: Tu Agente de Noticias")
st.write("Genera reportes de noticias personalizados con un toque de estilo.")

# Inputs del usuario
city = st.text_input("¿Qué ciudad quieres analizar?", "Tonalá, Jalisco")
topic = st.text_input("¿Qué tema te interesa?", "Tecnología y Empleo")

if st.button("Generar Reporte"):
    with st.spinner('NewsVibe está analizando y razonando...'):
        try:
            # 1. Obtenemos el reporte del agente
            report = fetch_and_analyze_news(city, topic)
            st.markdown("### Resumen del Reporte:")
            st.markdown(report)
            
            # 2. Generamos el audio
            asyncio.run(create_audio(report, "voice_temp.mp3"))
            
            # 3. Mezclamos con la música inteligente
            mix_with_music("voice_temp.mp3", report)
            
            # 4. Mostramos el resultado
            if os.path.exists("final_news_report.mp3"):
                st.audio("final_news_report.mp3", format="audio/mp3")
                st.success("¡Reporte listo para escuchar!")
            
        except Exception as e:
            st.error(f"Ocurrió un error: {e}")