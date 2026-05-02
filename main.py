"""
Proxy Inteligente - Generador de Tests usando FastAPI y Ollama.
Arquitectura basada en Data Oriented Programming (DOP).
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from config import settings
from models import InferenciaRequest, InferenciaResponse, ErrorResponse
from llm_service import OllamaService


# Instancia global del servicio
ollama_service: OllamaService | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gestión del ciclo de vida de la aplicación."""
    global ollama_service
    
    # Startup
    print(f"🚀 Iniciando {settings.app_name} v{settings.app_version}")
    print(f"📡 Conectando a Ollama: {settings.ollama_base_url}")
    print(f"🤖 Modelo: {settings.ollama_model}")
    print(f"🌡️  Temperature: {settings.llm_temperature}")
    
    ollama_service = OllamaService()
    
    yield
    
    # Shutdown
    print("🛑 Cerrando aplicación")
    ollama_service = None


# Inicializar FastAPI
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Proxy inteligente para generación automática de pruebas unitarias usando LLM local",
    lifespan=lifespan
)


@app.get(
    "/",
    summary="Health Check",
    tags=["Sistema"]
)
async def root():
    """Endpoint de verificación de salud."""
    return {
        "status": "online",
        "app": settings.app_name,
        "version": settings.app_version,
        "ollama_url": settings.ollama_base_url,
        "model": settings.ollama_model
    }


@app.post(
    "/proxy/generate",
    response_model=InferenciaResponse,
    responses={
        200: {
            "description": "Pruebas generadas exitosamente",
            "model": InferenciaResponse
        },
        422: {
            "description": "Error de validación",
            "model": ErrorResponse
        },
        500: {
            "description": "Error interno del servidor",
            "model": ErrorResponse
        }
    },
    summary="Generar Pruebas Unitarias",
    tags=["Proxy"]
)
async def generar_pruebas(request: InferenciaRequest) -> JSONResponse:
    """
    Genera pruebas unitarias para el código proporcionado.
    
    **Flujo:**
    1. Recibe código fuente y lenguaje
    2. Envía petición a Ollama con temperature=0.0
    3. Valida que la respuesta contenga código de pruebas válido
    4. Registra latencia y estado en consola
    5. Devuelve pruebas generadas o error estructurado
    
    **Validaciones:**
    - El código no puede estar vacío
    - El lenguaje no puede estar vacío
    - La salida debe contener palabras clave de testing
    - La salida no debe contener markdown ni prosa
    """
    if ollama_service is None:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content=ErrorResponse(
                error="Service Unavailable",
                detail="El servicio de Ollama no está inicializado"
            ).model_dump()
        )
    
    # Generar pruebas
    respuesta, status_code = await ollama_service.generar_pruebas(request)
    
    return JSONResponse(
        status_code=status_code,
        content=respuesta.model_dump()
    )


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
