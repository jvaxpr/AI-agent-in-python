# tools.py - Todas las herramientas
from datetime import datetime
from duckduckgo_search import DDGS

def search_web(query: str) -> str:
    """Buscar en la web"""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
            if results:
                response = f"Resultados para '{query}':\n"
                for i, r in enumerate(results, 1):
                    response += f"{i}. {r['title']}\n   {r['body'][:150]}...\n"
                return response
            return f"No se encontraron resultados para '{query}'"
    except Exception as e:
        return f"Error en busqueda: {e}"

def calculator(expression: str) -> str:
    """Calculadora"""
    try:
        safe_chars = set("0123456789+-*/(). ")
        if not all(c in safe_chars for c in expression):
            return "Expresion no valida"
        result = eval(expression, {"__builtins__": {}}, {})
        return f"{expression} = {result}"
    except:
        return f"No se pudo calcular: {expression}"

def get_time(_=None) -> str:
    """Obtener hora"""
    return f"Hora actual: {datetime.now().strftime('%H:%M:%S')}"

def get_date(_=None) -> str:
    """Obtener fecha"""
    return f"Fecha actual: {datetime.now().strftime('%d/%m/%Y')}"


TOOLS = {
    "search_web": search_web,
    "calculator": calculator,
    "get_time": get_time,
    "get_date": get_date,
}