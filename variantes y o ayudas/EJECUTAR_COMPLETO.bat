@echo off
title 🎮 LUDO Game - Versión Completa
echo ============================================
echo      INICIANDO LUDO GAME - COMPLETO
echo ============================================
echo.

REM Verificar instalación de Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python no está instalado o no está en PATH.
    echo Descargalo desde: https://www.python.org/downloads/
    pause
    exit /b
)

REM Verificar que el archivo principal exista
if not exist "ludo_game_complete.py" (
    echo ❌ No se encontró el archivo ludo_game_complete.py
    pause
    exit /b
)

REM Ejecutar el juego
echo 🚀 Ejecutando el juego...
python "ludo_game_complete.py"
echo.
echo ✅ El juego se cerró correctamente.
pause
exit
