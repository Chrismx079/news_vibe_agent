import os
import json
from google import genai  # Importación de la librería moderna
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

# Inicialización de clientes
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
# Usamos el cliente moderno de Google GenAI
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

MEMORY_FILE = "memory.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(news_list):
    with open(MEMORY_FILE, "w") as f:
        json.dump(news_list[-50:], f)

def fetch_and_analyze_news(city, topic):
    try:
        # Hacemos la consulta más potente especificando el contexto geográfico
        query = f"últimas noticias urgentes y polémica sobre {topic} en {city} hoy"
        # Usamos 'max_results' para tener más material de donde elegir
        search_result = tavily.search(query=query, search_depth="advanced", max_results=5)
        
        # 2. MEMORIA
        seen_news = load_memory()
        new_news = [n for n in search_result.get('results', []) if n['title'] not in seen_news]
        
        if not new_news:
            return "No encontré noticias nuevas hoy. ¡Todo está tranquilo!"
            
        save_memory(seen_news + [n['title'] for n in new_news])
        
        # 3. RAZONAMIENTO con el nuevo cliente
        system_instruction = """
        Actúa como 'NewsVibe', un YouTuber relajado.
        Analiza las noticias y entrega: 1. Termómetro de Relevancia (1-10). 2. Contexto Fast-Track. 3. Vibe Check Global. 4. Localizador de Oportunidades. 5. Script de 30s conversacional.
        REGLA DE ORO: El script debe ser 100% natural, sin usar abreviaturas raras que una IA de voz no pueda leer bien. Añade la etiqueta [MUSIC_CUE: LOFI] al final.
        """
        
        # Llamada moderna a la API
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=f"{system_instruction} \n Noticias: {json.dumps(new_news)}"
        )
        
        return response.text
        
    except Exception as e:
        return f"Ups, hubo un problema técnico: {str(e)}"