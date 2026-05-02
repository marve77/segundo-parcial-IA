"""
Script de ejemplo para probar el Proxy Inteligente.
Ejecuta peticiones de ejemplo al endpoint /proxy/generate.
"""
import asyncio
import httpx


EJEMPLOS_CODIGO = {
    "python": """
def suma(a: int, b: int) -> int:
    '''Suma dos números enteros.'''
    return a + b

def factorial(n: int) -> int:
    '''Calcula el factorial de un número.'''
    if n <= 1:
        return 1
    return n * factorial(n - 1)
""",
    "javascript": """
function multiplicar(a, b) {
    return a * b;
}

function esPar(numero) {
    return numero % 2 === 0;
}
""",
    "java": """
public class Calculator {
    public int divide(int a, int b) {
        if (b == 0) {
            throw new IllegalArgumentException("No se puede dividir por cero");
        }
        return a / b;
    }
}
"""
}


async def probar_endpoint(lenguaje: str, codigo: str):
    """Prueba el endpoint con un ejemplo de código."""
    print(f"\n{'='*60}")
    print(f"🧪 Probando generación de tests para: {lenguaje.upper()}")
    print(f"{'='*60}\n")
    
    async with httpx.AsyncClient(timeout=120.0) as client:
        try:
            response = await client.post(
                "http://localhost:8000/proxy/generate",
                json={
                    "lenguaje": lenguaje,
                    "codigo": codigo
                }
            )
            
            print(f"Status Code: {response.status_code}\n")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ PRUEBAS GENERADAS:")
                print("-" * 60)
                print(data["pruebas_generadas"])
                print("-" * 60)
                print(f"\n⏱️  Latencia: {data['latencia_ms']} ms")
            else:
                print("❌ ERROR:")
                print(response.json())
        
        except Exception as e:
            print(f"❌ Error en la petición: {e}")


async def main():
    """Ejecuta todos los ejemplos."""
    print("\n🚀 Iniciando pruebas del Proxy Inteligente")
    print(f"📡 Endpoint: http://localhost:8000/proxy/generate\n")
    
    for lenguaje, codigo in EJEMPLOS_CODIGO.items():
        await probar_endpoint(lenguaje, codigo)
        await asyncio.sleep(1)  # Pausa entre peticiones
    
    print(f"\n{'='*60}")
    print("✨ Pruebas completadas")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    asyncio.run(main())
