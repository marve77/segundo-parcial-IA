# 🧠 Proxy Inteligente - Generador de Tests con LLM

Proxy inteligente desarrollado con **FastAPI** que genera pruebas unitarias automáticamente usando **Ollama** como motor de inferencia local. Implementa principios de **Data Oriented Programming (DOP)** con estructuras inmutables y validación rigurosa.

## 🎯 Características Principales

- ✅ **Arquitectura DOP**: Modelos inmutables con Pydantic (`frozen=True`)
- ✅ **Validación Rigurosa**: Campos obligatorios y no vacíos
- ✅ **Peticiones Asíncronas**: Cliente HTTP con httpx
- ✅ **Temperature 0.0**: Resultados determinísticos
- ✅ **System Prompt Optimizado**: Genera solo código sin prosa
- ✅ **Validación de Salida**: Verifica palabras clave de testing
- ✅ **Manejo de Errores**: Respuestas JSON estructuradas
- ✅ **Logging Detallado**: Timestamp, lenguaje, latencia y estado

## 📁 Estructura del Proyecto

```
segundo-parcial-IA/
├── main.py              # Aplicación FastAPI principal
├── config.py            # Configuración centralizada
├── models.py            # Modelos Pydantic (DOP)
├── validators.py        # Validadores de salida
├── llm_service.py       # Servicio de inferencia con Ollama
├── test_example.py      # Script de prueba
├── requirements.txt     # Dependencias Python
├── .env.example         # Variables de entorno de ejemplo
├── .gitignore          # Archivos ignorados por Git
└── README.md           # Este archivo
```

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd segundo-parcial-IA
```

### 2. Crear entorno virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

```bash
cp .env.example .env
```

Edita `.env` si necesitas cambiar la configuración de Ollama.

### 5. Instalar y ejecutar Ollama

**Descargar Ollama:**
- Windows/Mac: https://ollama.ai/download
- Linux: `curl https://ollama.ai/install.sh | sh`

**Descargar el modelo:**
```bash
ollama pull llama3.2
```

**Verificar que Ollama está corriendo:**
```bash
ollama list
```

## ▶️ Ejecución

### Iniciar el servidor

```bash
python main.py
```

El servidor estará disponible en: **http://localhost:8000**

### Documentación interactiva

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Probar con ejemplos

```bash
python test_example.py
```

## 📡 API Endpoints

### GET `/`
Health check del servidor.

**Respuesta:**
```json
{
  "status": "online",
  "app": "Proxy Inteligente - Generador de Tests",
  "version": "1.0.0",
  "ollama_url": "http://localhost:11434",
  "model": "llama3.2"
}
```

### POST `/proxy/generate`
Genera pruebas unitarias para el código proporcionado.

**Request Body:**
```json
{
  "lenguaje": "python",
  "codigo": "def suma(a: int, b: int) -> int:\n    return a + b"
}
```

**Respuesta exitosa (200):**
```json
{
  "lenguaje": "python",
  "pruebas_generadas": "import pytest\n\ndef test_suma():\n    assert suma(2, 3) == 5\n    assert suma(0, 0) == 0\n    assert suma(-1, 1) == 0",
  "latencia_ms": 1523.45
}
```

**Respuesta de error (500):**
```json
{
  "error": "Internal Server Error",
  "detail": "No se pudo conectar con Ollama en http://localhost:11434"
}
```

## 🧪 Ejemplo de Uso con cURL

```bash
curl -X POST "http://localhost:8000/proxy/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "lenguaje": "python",
    "codigo": "def multiplicar(a, b):\n    return a * b"
  }'
```

## 🧪 Ejemplo de Uso con Python

```python
import httpx
import asyncio

async def generar_tests():
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/proxy/generate",
            json={
                "lenguaje": "python",
                "codigo": "def suma(a, b):\n    return a + b"
            }
        )
        print(response.json())

asyncio.run(generar_tests())
```

## 🔧 Configuración Avanzada

### Cambiar el modelo de Ollama

Edita `.env`:
```env
OLLAMA_MODEL=codellama
```

### Ajustar timeout

```env
OLLAMA_TIMEOUT=180
```

### Cambiar puerto del servidor

```bash
uvicorn main:app --host 0.0.0.0 --port 8080
```

## 📊 Formato de Logs

Cada petición genera un log con el siguiente formato:

```
[2026-05-02 10:30:45] | [PYTHON] | [1523.45 ms] | [Success]
[2026-05-02 10:31:12] | [JAVASCRIPT] | [2105.78 ms] | [Success]
[2026-05-02 10:32:03] | [JAVA] | [890.23 ms] | [Fail]
```

## ✅ Validaciones Implementadas

1. **Campos obligatorios**: `lenguaje` y `codigo` no pueden estar vacíos
2. **Inmutabilidad**: Todos los modelos son `frozen=True`
3. **Salida del LLM**: Debe contener palabras clave de testing (`assert`, `test`, `expect`, etc.)
4. **Sin markdown**: Se remueven bloques ` ``` ` automáticamente
5. **Sin prosa**: El system prompt prohíbe explicaciones y saludos

## 🏗️ Arquitectura DOP

El proyecto sigue principios de **Data Oriented Programming**:

- **Inmutabilidad**: Modelos frozen con Pydantic
- **Validación en construcción**: Validators en tiempo de creación
- **Separación de datos y lógica**: Modelos vs. Servicios
- **Transformaciones puras**: Funciones sin efectos secundarios

## 🛠️ Stack Tecnológico

- **FastAPI** 0.109.0 - Framework web asíncrono
- **Pydantic** 2.6.0 - Validación de datos
- **httpx** 0.26.0 - Cliente HTTP asíncrono
- **Uvicorn** 0.27.0 - Servidor ASGI
- **Ollama** - Motor de inferencia LLM local

## 📝 Lenguajes Soportados

El proxy puede generar tests para múltiples lenguajes:

- Python (pytest)
- JavaScript/TypeScript (Jest)
- Java (JUnit 5)
- C# (NUnit/xUnit)
- Go (testing package)
- Ruby (RSpec)

## 🐛 Troubleshooting

### Error: "No se pudo conectar con Ollama"

```bash
# Verificar que Ollama está corriendo
ollama list

# Si no está corriendo, iniciarlo
ollama serve
```

### Error: "Model not found"

```bash
# Descargar el modelo
ollama pull llama3.2
```

### Tests generados contienen markdown

El validador debería limpiarlos automáticamente. Si persiste, verifica el system prompt en `config.py`.

## 📄 Licencia

Este proyecto es parte del curso de Inteligencia Artificial - Universidad Mariano Gálvez.

## 👨‍💻 Autor

Desarrollado como parte del Segundo Parcial - Noveno Semestre

---

**¿Preguntas o problemas?** Revisa los logs del servidor y la documentación de Ollama.
ejercicio practico de segundo parcial
