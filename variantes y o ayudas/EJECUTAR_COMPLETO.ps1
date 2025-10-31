Write-Host "============================================" -ForegroundColor Cyan
Write-Host "     🎮 INICIANDO LUDO GAME - COMPLETO" -ForegroundColor Yellow
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Verificar Python
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Python no está instalado o no está en PATH." -ForegroundColor Red
    Write-Host "Instalalo desde: https://www.python.org/downloads/"
    Read-Host "Presiona Enter para salir"
    exit
}

# Verificar que el archivo exista
if (-not (Test-Path "ludo_game_complete.py")) {
    Write-Host "❌ No se encontró el archivo ludo_game_complete.py" -ForegroundColor Red
    Read-Host "Presiona Enter para salir"
    exit
}

# Ejecutar el juego
Write-Host "🚀 Ejecutando el juego..." -ForegroundColor Green
python "ludo_game_complete.py"

Write-Host ""
Write-Host "✅ El juego se cerró correctamente." -ForegroundColor Green
Read-Host "Presiona Enter para salir"
