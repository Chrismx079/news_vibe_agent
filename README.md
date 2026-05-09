# NewsVibe Agent

NewsVibe es un agente de noticias en Python que busca noticias recientes por ciudad y tema, las analiza con IA y genera un reporte conversacional en espanol. Tambien convierte el reporte a audio con voz sintetica y lo mezcla con musica de fondo segun el tono del contenido.

## Caracteristicas

- Busqueda de noticias recientes con Tavily.
- Analisis y redaccion del reporte usando Google GenAI.
- Memoria local para evitar repetir titulares ya procesados.
- Interfaz web sencilla con Streamlit.
- Generacion de voz en espanol de Mexico con `edge-tts`.
- Mezcla de voz con musica de fondo usando `pydub`.
- Seleccion automatica de pista musical segun el contenido del reporte.

## Estructura del proyecto

```text
news_vibe_agent/
├── app.py                  # Interfaz Streamlit
├── main.py                 # Ejecucion por consola
├── agent_logic.py          # Busqueda, memoria y analisis con IA
├── audio_engine.py         # Sintesis de voz y mezcla musical
├── audioop.py              # Compatibilidad local para audio
├── memory.json             # Titulares ya procesados
├── requirements.txt        # Dependencias Python
├── assets/                 # Pistas de musica de fondo
├── voice_temp.mp3          # Audio temporal de voz
└── final_news_report.mp3   # Reporte final generado
```

## Requisitos

- Python 3.10 o superior.
- Una API key de Tavily.
- Una API key de Google GenAI.
- FFmpeg instalado y disponible en el `PATH` para que `pydub` pueda procesar archivos MP3.

## Instalacion

1. Crea y activa un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instala las dependencias:

```powershell
pip install -r requirements.txt
```

3. Crea un archivo `.env` en la raiz del proyecto con tus claves:

```env
TAVILY_API_KEY=tu_clave_de_tavily
GOOGLE_API_KEY=tu_clave_de_google
```

## Uso

### Ejecutar la interfaz web

```powershell
streamlit run app.py
```

Desde la interfaz puedes elegir la ciudad y el tema que quieres analizar. Al generar el reporte, la app muestra el resumen y reproduce el archivo de audio final.

### Ejecutar por consola

```powershell
python main.py
```

El modo consola usa los valores configurados en `main.py`:

```python
city = "Tonala, Jalisco"
topic = "Tecnologia y Empleo"
```

## Salidas generadas

- `voice_temp.mp3`: archivo temporal con la voz generada.
- `final_news_report.mp3`: reporte final con voz y musica de fondo.
- `memory.json`: memoria local de titulares ya usados para evitar repeticiones.

## Notas

- Las pistas musicales deben existir dentro de `assets/`.
- Si falla la mezcla con musica, el sistema intenta exportar solo la voz.
- El proyecto depende de servicios externos, por lo que requiere conexion a internet y claves API validas.
