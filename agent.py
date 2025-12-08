# agent.py - Agente principal (sin emojis)
import google.generativeai as genai
from tools import TOOLS

class GeminiAgent:
    def __init__(self, api_key: str, model: str = "models/gemini-1.0-pro"):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model)
        self.history = []
        self.tools = TOOLS
    
    def ask(self, question: str) -> str:
        # Verificar comando directo
        direct = self._check_direct_command(question)
        if direct:
            return direct
        
        # Construir y procesar
        prompt = self._build_prompt(question)
        response = self.model.generate_content(prompt)
        return self._process_response(question, response.text.strip())
    
    def _check_direct_command(self, question: str):
        question_lower = question.lower().strip()
        
        if question_lower.startswith(("busca ", "search ")):
            if question_lower.startswith("busca "):
                query = question[6:].strip()
            else:
                query = question[7:].strip()
            if query:
                return self.tools["search_web"](query)
        
        if question_lower.startswith(("calcula ", "calc ")):
            if question_lower.startswith("calcula "):
                expr = question[8:].strip()
            else:
                expr = question[5:].strip()
            if expr:
                return self.tools["calculator"](expr)
        
        if question_lower in ["hora", "time", "que hora es"]:
            return self.tools["get_time"]()
        
        if question_lower in ["fecha", "date", "que fecha es"]:
            return self.tools["get_date"]()
        
        return None
    
    def _build_prompt(self, question: str) -> str:
        # Listar herramientas disponibles
        tools_list = ", ".join(self.tools.keys())
        
        # Historial de conversacion
        history_text = ""
        if self.history:
            history_text = "Historial reciente:\n"
            for msg in self.history[-3:]:
                role = "Usuario" if msg["role"] == "user" else "Asistente"
                history_text += f"{role}: {msg['content']}\n"
            history_text += "\n"
        
        # Instrucciones para usar herramientas
        instructions = f"""Tienes acceso a estas herramientas: {tools_list}

Si necesitas usar una herramienta, responde exactamente con:
TOOL: nombre_herramienta|entrada

Ejemplos:
Usuario: Que hora es?
Asistente: TOOL: get_time|
Usuario: Calcula 15 * 3
Asistente: TOOL: calculator|15 * 3
Usuario: Busca noticias
Asistente: TOOL: search_web|noticias

Si NO necesitas herramienta, responde normalmente.
"""
        
        prompt = f"""{instructions}
{history_text}Usuario: {question}
Asistente:"""
        
        return prompt
    
    def _process_response(self, question: str, answer: str) -> str:
        if answer.startswith("TOOL:"):
            # Formato: TOOL: nombre|entrada
            tool_part = answer[5:].strip()
            
            if "|" in tool_part:
                tool_name, tool_input = tool_part.split("|", 1)
                tool_name = tool_name.strip()
                tool_input = tool_input.strip()
                
                if tool_name in self.tools:
                    print(f"Ejecutando herramienta: {tool_name}")
                    result = self.tools[tool_name](tool_input)
                    
                    # Guardar en historial
                    self.history.append({"role": "user", "content": question})
                    self.history.append({"role": "assistant", "content": result})
                    
                    return result
        
        # Respuesta normal
        self.history.append({"role": "user", "content": question})
        self.history.append({"role": "assistant", "content": answer})
        
        return answer
    
    def clear_history(self):
        """Limpiar historial de conversacion"""
        self.history = []
        print("Historial limpiado")
    
    def run_interactive(self):
        """Modo interactivo con bienvenida personalizada"""
        print("\n" + "=" * 50)
        print("AGENTE GEMINI - MODO INTERACTIVO")
        print("=" * 50)
        
        # Mensaje de bienvenida y pregunta inicial
        print("\nHola! Soy tu Agente Gemini.")
        print("En que te puedo ayudar hoy?")
        
        # Mostrar comandos disponibles
        print("\nComandos disponibles:")
        print("  /tools    - Ver todas las herramientas")
        print("  /clear    - Limpiar historial de conversacion")
        print("  /history  - Ver historial reciente")
        print("  /help     - Mostrar esta ayuda")
        print("  /exit     - Salir del programa")
        
        print("\n" + "=" * 50)
        print("Puedes empezar a escribir tus preguntas...")
        print("=" * 50)
        
        # El agente hace la primera pregunta
        first_question = self.ask("Saluda al usuario de manera amigable y preguntale en que puedes ayudar")
        print(f"\nAI: {first_question}")
        
        while True:
            try:
                user_input = input("\nTu: ").strip()
                
                if not user_input:
                    continue
                
                # Comandos especiales
                if user_input.lower() == "/exit":
                    print("\nAI: Gracias por usar el Agente Gemini! Hasta luego.")
                    break
                
                elif user_input.lower() == "/tools":
                    print("\nHerramientas disponibles:")
                    print("  • search_web   - Buscar informacion en internet")
                    print("  • calculator   - Realizar calculos matematicos")
                    print("  • get_time     - Obtener la hora actual")
                    print("  • get_date     - Obtener la fecha actual")
                    continue
                
                elif user_input.lower() == "/clear":
                    self.clear_history()
                    print("\nHistorial de conversacion limpiado correctamente.")
                    continue
                
                elif user_input.lower() == "/history":
                    if not self.history:
                        print("\nEl historial de conversacion esta vacio.")
                    else:
                        total_messages = min(10, len(self.history))
                        print(f"\nHistorial (ultimas {total_messages} conversaciones):")
                        for i, msg in enumerate(self.history[-10:], 1):
                            prefix = "Tu" if msg["role"] == "user" else "AI"
                            content = msg['content']
                            # Mostrar contenido truncado si es muy largo
                            if len(content) > 80:
                                display_content = content[:77] + "..."
                            else:
                                display_content = content
                            print(f"{i:2d}. {prefix}: {display_content}")
                    continue
                
                elif user_input.lower() == "/help":
                    print("\nAyuda - Comandos disponibles:")
                    print("  /tools    - Ver herramientas")
                    print("  /clear    - Limpiar historial")
                    print("  /history  - Ver conversacion anterior")
                    print("  /help     - Mostrar esta ayuda")
                    print("  /exit     - Salir")
                    print("\nEjemplos de uso:")
                    print("  • 'busca informacion sobre Python'")
                    print("  • 'calcula 15 * 3 + 20'")
                    print("  • 'que hora es'")
                    print("  • 'que fecha es hoy'")
                    continue
                
                # Procesar pregunta normal
                print("Pensando...", end="", flush=True)
                response = self.ask(user_input)
                print("\r" + " " * 30 + "\r", end="")  # Limpiar linea
                print(f"AI: {response}")
                
            except KeyboardInterrupt:
                print("\n\nPrograma interrumpido por el usuario.")
                print("AI: Hasta pronto!")
                break
            except Exception as e:
                print(f"\nError: {e}")
                print("Intenta de nuevo o usa el comando /help para ayuda.")