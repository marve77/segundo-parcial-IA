"""
Script de ejemplo para probar el Proxy Inteligente con código Java.
Ejecuta peticiones de ejemplo al endpoint /proxy/generate.
"""
import asyncio
import httpx


CODIGO_JAVA = """
public class Calculator {
    
    public int suma(int a, int b) {
        return a + b;
    }
    
    public int resta(int a, int b) {
        return a - b;
    }
    
    public int multiplicar(int a, int b) {
        return a * b;
    }
    
    public double dividir(int a, int b) {
        if (b == 0) {
            throw new IllegalArgumentException("No se puede dividir por cero");
        }
        return (double) a / b;
    }
    
    public boolean esPar(int numero) {
        return numero % 2 == 0;
    }
    
    public int factorial(int n) {
        if (n < 0) {
            throw new IllegalArgumentException("El factorial no existe para números negativos");
        }
        if (n == 0 || n == 1) {
            return 1;
        }
        return n * factorial(n - 1);
    }
}
"""


async def probar_java():
    """Prueba el endpoint con código Java."""
    print(f"\n{'='*60}")
    print(f"🧪 Probando generación de tests para: JAVA")
    print(f"{'='*60}\n")
    
    print("📄 Código a probar:")
    print("-" * 60)
    print(CODIGO_JAVA.strip())
    print("-" * 60)
    print("\n⏳ Generando pruebas unitarias con JUnit...\n")
    
    async with httpx.AsyncClient(timeout=120.0) as client:
        try:
            response = await client.post(
                "http://localhost:8000/proxy/generate",
                json={
                    "lenguaje": "java",
                    "codigo": CODIGO_JAVA
                }
            )
            
            print(f"Status Code: {response.status_code}\n")
            
            if response.status_code == 200:
                data = response.json()
                print("✅ PRUEBAS JUNIT GENERADAS:")
                print("=" * 60)
                print(data["pruebas_generadas"])
                print("=" * 60)
                print(f"\n⏱️  Latencia: {data['latencia_ms']} ms")
                print(f"🎯 Lenguaje: {data['lenguaje']}")
            else:
                print("❌ ERROR:")
                print(response.json())
        
        except httpx.ConnectError:
            print("❌ Error: No se pudo conectar al servidor")
            print("💡 Asegúrate de que el servidor esté corriendo: python main.py")
        
        except Exception as e:
            print(f"❌ Error en la petición: {e}")


async def main():
    """Ejecuta la prueba de Java."""
    print("\n🚀 Iniciando prueba con código Java")
    print(f"📡 Endpoint: http://localhost:8000/proxy/generate\n")
    
    await probar_java()
    
    print(f"\n{'='*60}")
    print("✨ Prueba completada")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    asyncio.run(main())
