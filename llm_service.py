"""
Servicio para interacción con Ollama LLM.
"""
import time
from datetime import datetime
from typing import Final
import httpx
from config import settings, SYSTEM_PROMPT
from models import InferenciaRequest, InferenciaResponse, ErrorResponse
from validators import validar_salida_llm, limpiar_salida


class OllamaService:
    """Servicio para realizar inferencias con Ollama."""
    
    def __init__(self):
        self.base_url: Final[str] = settings.ollama_base_url
        self.model: Final[str] = settings.ollama_model
        self.timeout: Final[int] = settings.ollama_timeout
    
    async def generar_pruebas(
        self, 
        request: InferenciaRequest
    ) -> tuple[InferenciaResponse | ErrorResponse, int]:
        """
        Genera pruebas unitarias usando Ollama.
        
        Args:
            request: Solicitud de inferencia
            
        Returns:
            Tupla (respuesta, status_code)
        """
        inicio = time.perf_counter()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "Fail"
        
        try:
            # Construir el prompt
            prompt = self._construir_prompt(request)
            
            # Realizar petición a Ollama
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "system": SYSTEM_PROMPT,
                        "stream": False,
                        "options": {
                            "temperature": settings.llm_temperature,
                            "num_predict": settings.llm_max_tokens,
                        }
                    }
                )
                
                response.raise_for_status()
                data = response.json()
                
                # Extraer respuesta del LLM
                salida_llm = data.get("response", "").strip()
                
                # Limpiar salida
                salida_limpia = limpiar_salida(salida_llm)
                
                # Validar salida
                es_valido, mensaje_error = validar_salida_llm(salida_limpia)
                
                if not es_valido:
                    return (
                        ErrorResponse(
                            error="Invalid LLM Output",
                            detail=f"Validación fallida: {mensaje_error}"
                        ),
                        422
                    )
                
                # Calcular latencia
                latencia_ms = (time.perf_counter() - inicio) * 1000
                status = "Success"
                
                return (
                    InferenciaResponse(
                        lenguaje=request.lenguaje,
                        pruebas_generadas=salida_limpia,
                        latencia_ms=round(latencia_ms, 2)
                    ),
                    200
                )
        
        except httpx.TimeoutException as e:
            latencia_ms = (time.perf_counter() - inicio) * 1000
            return (
                ErrorResponse(
                    error="Internal Server Error",
                    detail=f"Timeout al conectar con Ollama: {str(e)}"
                ),
                500
            )
        
        except httpx.ConnectError as e:
            latencia_ms = (time.perf_counter() - inicio) * 1000
            return (
                ErrorResponse(
                    error="Internal Server Error",
                    detail=f"No se pudo conectar con Ollama en {self.base_url}: {str(e)}"
                ),
                500
            )
        
        except httpx.HTTPStatusError as e:
            latencia_ms = (time.perf_counter() - inicio) * 1000
            return (
                ErrorResponse(
                    error="Internal Server Error",
                    detail=f"Error HTTP de Ollama: {e.response.status_code} - {str(e)}"
                ),
                500
            )
        
        except Exception as e:
            latencia_ms = (time.perf_counter() - inicio) * 1000
            return (
                ErrorResponse(
                    error="Internal Server Error",
                    detail=f"Error inesperado: {str(e)}"
                ),
                500
            )
        
        finally:
            # Logging obligatorio
            latencia_ms = (time.perf_counter() - inicio) * 1000
            print(
                f"[{timestamp}] | [{request.lenguaje.upper()}] | "
                f"[{latencia_ms:.2f} ms] | [{status}]"
            )
    
    def _construir_prompt(self, request: InferenciaRequest) -> str:
        """
        Construye el prompt para el LLM.
        
        Args:
            request: Solicitud de inferencia
            
        Returns:
            Prompt formateado
        """
        return f"""Lenguaje: {request.lenguaje}

Código fuente:
{request.codigo}

Genera las pruebas unitarias para este código."""
