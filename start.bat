@echo off
echo ========================================
echo  Proxy Inteligente - Generador de Tests
echo ========================================
echo.

REM Verificar si existe el entorno virtual
if not exist "venv\" (
    echo [!] Creando entorno virtual...
    python -m venv venv
    echo [+] Entorno virtual creado
    echo.
)

REM Activar entorno virtual
echo [*] Activando entorno virtual...
call venv\Scripts\activate.bat

REM Instalar dependencias
if not exist "venv\Lib\site-packages\fastapi\" (
    echo [*] Instalando dependencias...
    pip install -q -r requirements.txt
    echo [+] Dependencias instaladas
    echo.
)

REM Verificar archivo .env
if not exist ".env" (
    echo [!] Creando archivo .env desde .env.example...
    copy .env.example .env >nul
    echo [+] Archivo .env creado
    echo.
)

REM Verificar si Ollama está corriendo
echo [*] Verificando conexion con Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo [!] ADVERTENCIA: No se puede conectar a Ollama
    echo [!] Asegurate de que Ollama este corriendo: ollama serve
    echo.
    pause
)

REM Iniciar servidor
echo.
echo ========================================
echo  Iniciando servidor FastAPI
echo ========================================
echo.
echo [+] Servidor: http://localhost:8000
echo [+] Docs: http://localhost:8000/docs
echo.
echo Presiona Ctrl+C para detener el servidor
echo.

python main.py
