@echo off
echo ========================================
echo  Ejecutando Tests de Ejemplo
echo ========================================
echo.

call venv\Scripts\activate.bat

echo [*] Asegurate de que el servidor este corriendo
echo [*] en otra terminal: python main.py
echo.
pause

python test_example.py

pause
