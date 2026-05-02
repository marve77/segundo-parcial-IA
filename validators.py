"""
Validadores de salida del LLM.
"""
from typing import Final, Set


# Palabras clave de testing por lenguaje
TESTING_KEYWORDS: Final[Set[str]] = {
    "assert", "test", "expect", "should", "describe", "it",
    "unittest", "pytest", "jest", "junit", "nunit", "rspec",
    "def test_", "function test", "func Test", "public void test",
    "@test", "[test]", "test(", "it(", "describe("
}


def validar_salida_llm(salida: str) -> tuple[bool, str]:
    """
    Valida que la salida del LLM sea código de pruebas válido.
    
    Args:
        salida: Texto devuelto por el LLM
        
    Returns:
        Tupla (es_valido, mensaje_error)
    """
    if not salida or not salida.strip():
        return False, "La salida del LLM está vacía"
    
    salida_lower = salida.lower()
    
    # Verificar que contenga al menos una palabra clave de testing
    tiene_keywords = any(keyword in salida_lower for keyword in TESTING_KEYWORDS)
    
    if not tiene_keywords:
        return False, "La salida no contiene palabras clave de testing válidas"
    
    # Verificar que no contenga bloques markdown
    if "```" in salida:
        return False, "La salida contiene bloques markdown no permitidos"
    
    # Verificar que tenga una longitud razonable
    if len(salida.strip()) < 10:
        return False, "La salida es demasiado corta para ser código de pruebas válido"
    
    return True, ""


def limpiar_salida(salida: str) -> str:
    """
    Limpia la salida del LLM removiendo elementos no deseados.
    
    Args:
        salida: Texto devuelto por el LLM
        
    Returns:
        Texto limpio
    """
    # Remover bloques markdown si existen
    if "```" in salida:
        lineas = []
        dentro_bloque = False
        for linea in salida.split("\n"):
            if linea.strip().startswith("```"):
                dentro_bloque = not dentro_bloque
                continue
            if not dentro_bloque or linea.strip():
                lineas.append(linea)
        salida = "\n".join(lineas)
    
    return salida.strip()
