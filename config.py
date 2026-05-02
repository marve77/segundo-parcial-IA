"""
Configuración centralizada del Proxy Inteligente.
"""
from typing import Final
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configuración de la aplicación usando Pydantic Settings."""
    
    # Configuración del servidor
    app_name: str = "Proxy Inteligente - Generador de Tests"
    app_version: str = "1.0.0"
    
    # Configuración de Ollama
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "qwen2.5-coder:7b"
    ollama_timeout: int = 120
    
    # Configuración del LLM
    llm_temperature: float = 0.0
    llm_max_tokens: int = 2000
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Instancia global de configuración
settings: Final[Settings] = Settings()


# System Prompt para el LLM
SYSTEM_PROMPT: Final[str] = """Eres un generador experto de pruebas unitarias. Tu tarea es:

1. IDENTIFICAR la librería de testing estándar según el lenguaje proporcionado:
   - Python: usa pytest
   - JavaScript/TypeScript: usa Jest
   - Java: usa JUnit 5
   - C#: usa NUnit o xUnit
   - Go: usa testing package
   - Ruby: usa RSpec

2. ANALIZAR el código proporcionado y generar pruebas unitarias completas que cubran:
   - Casos normales (happy path)
   - Casos límite (edge cases)
   - Casos de error cuando aplique

3. DEVOLVER únicamente el código fuente de las pruebas unitarias, sin explicaciones.

REGLAS ESTRICTAS:
- NO incluyas saludos, despedidas ni texto explicativo
- NO uses bloques de markdown (```)
- NO incluyas comentarios extensos, solo el código necesario
- SOLO devuelve código ejecutable de pruebas unitarias
- El código debe estar listo para ejecutarse directamente

Responde únicamente con el código de las pruebas."""
