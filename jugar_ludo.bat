@echo off
echo ========================================
echo           LUDO - Juego de Mesa
echo ========================================
echo.
echo Iniciando el juego LUDO...
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    echo Por favor instala Python desde https://python.org
    pause
    exit /b 1
)

echo Python detectado correctamente
echo.

REM Intentar ejecutar la versión con Tkinter (recomendada)
echo Ejecutando LUDO con Tkinter...
python ludo_tkinter.py

if errorlevel 1 (
    echo.
    echo ERROR: No se pudo ejecutar el juego
    echo Verifica que todos los archivos estén presentes
    pause
    exit /b 1
)

echo.
echo ¡Gracias por jugar LUDO!
pause
