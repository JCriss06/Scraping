@echo off
REM Script para ejecutar el TDLR Scraper - VERSIÓN 7.0

echo.
echo ════════════════════════════════════════════════════════════════════════════════
echo                   TDLR CONSTRUCTION PERMITS SCRAPER
echo                       Versión 7.0 (Final - Limpio)
echo ════════════════════════════════════════════════════════════════════════════════
echo.

cd C:\Users\fatim\Documents\Scraping

if not exist ".\.venv" (
    echo ✗ Error: Entorno virtual no encontrado
    pause
    exit /b 1
)

echo ✓ Iniciando script...
echo.

.\.venv\Scripts\python tdlr_scraper_v7.py

echo.
echo ════════════════════════════════════════════════════════════════════════════════
echo ✅ COMPLETADO
echo ════════════════════════════════════════════════════════════════════════════════
echo.

pause
