"""
Modelos de datos usando Pydantic (DOP - Data Oriented Programming).
Todas las estructuras son inmutables para garantizar consistencia.
"""
from pydantic import BaseModel, Field, field_validator
from typing import Literal


class InferenciaRequest(BaseModel):
    """
    Request para generación de pruebas unitarias.
    Inmutable y validado en construcción.
    """
    
    lenguaje: str = Field(
        ...,
        min_length=1,
        description="Lenguaje de programación del código fuente"
    )
    codigo: str = Field(
        ...,
        min_length=1,
        description="Código fuente para el cual generar pruebas unitarias"
    )
    
    @field_validator('lenguaje')
    @classmethod
    def lenguaje_no_vacio(cls, v: str) -> str:
        """Valida que el lenguaje no esté vacío después de eliminar espacios."""
        if not v.strip():
            raise ValueError("El campo 'lenguaje' no puede estar vacío")
        return v.strip().lower()
    
    @field_validator('codigo')
    @classmethod
    def codigo_no_vacio(cls, v: str) -> str:
        """Valida que el código no esté vacío después de eliminar espacios."""
        if not v.strip():
            raise ValueError("El campo 'codigo' no puede estar vacío")
        return v.strip()
    
    model_config = {
        "frozen": True,  # Inmutabilidad garantizada
        "str_strip_whitespace": True,
        "json_schema_extra": {
            "examples": [
                {
                    "lenguaje": "python",
                    "codigo": "def suma(a: int, b: int) -> int:\n    return a + b"
                }
            ]
        }
    }


class InferenciaResponse(BaseModel):
    """
    Respuesta exitosa de generación de pruebas.
    """
    
    lenguaje: str = Field(..., description="Lenguaje del código original")
    pruebas_generadas: str = Field(..., description="Código de pruebas unitarias generado")
    latencia_ms: float = Field(..., ge=0, description="Latencia de generación en milisegundos")
    
    model_config = {
        "frozen": True,
        "json_schema_extra": {
            "examples": [
                {
                    "lenguaje": "python",
                    "pruebas_generadas": "import pytest\n\ndef test_suma():\n    assert suma(2, 3) == 5",
                    "latencia_ms": 1523.45
                }
            ]
        }
    }


class ErrorResponse(BaseModel):
    """
    Respuesta de error estandarizada.
    """
    
    error: str = Field(..., description="Tipo de error")
    detail: str = Field(..., description="Descripción detallada del error")
    
    model_config = {
        "frozen": True,
        "json_schema_extra": {
            "examples": [
                {
                    "error": "Internal Server Error",
                    "detail": "No se pudo conectar al servicio de Ollama"
                }
            ]
        }
    }
