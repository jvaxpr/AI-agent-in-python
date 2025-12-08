# main.py - 
import os
from dotenv import load_dotenv
from agent import GeminiAgent

def main():
    # 1. Cargar variables de entorno (igual que él)
    load_dotenv()
    
    # 2. Obtener API key
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("ERROR: GOOGLE_API_KEY no encontrada en .env")
        print("Agrega esta linea a tu archivo .env:")
        print("GOOGLE_API_KEY=tu_key_aqui")
        return
    
    # 3. Crear agente (igual que él crea su agente)
    print("Inicializando Agente Gemini...")
    agent = GeminiAgent(api_key=api_key)
    
    # 4. Ir DIRECTAMENTE al modo interactivo (como él hace)
    agent.run_interactive()

if __name__ == "__main__":
    main()