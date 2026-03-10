@echo off
setlocal

cd /d "%~dp0"

echo ========================================
echo  Generacion completa de PDFs QA
echo ========================================

if not exist "generar_pdfs_qa.bat" (
  echo ERROR: No se encontro generar_pdfs_qa.bat
  exit /b 1
)

if not exist "generar_pdfs_comunicacion.bat" (
  echo ERROR: No se encontro generar_pdfs_comunicacion.bat
  exit /b 1
)

echo.
echo [1/2] Ejecutando exportacion QA...
call "generar_pdfs_qa.bat"
if errorlevel 1 (
  echo ERROR: Fallo la exportacion QA.
  exit /b 1
)

echo.
echo [2/2] Ejecutando exportacion comunicacion...
call "generar_pdfs_comunicacion.bat"
if errorlevel 1 (
  echo ERROR: Fallo la exportacion de comunicacion.
  exit /b 1
)

echo.
echo ========================================
echo  Proceso completado correctamente
echo ========================================
echo Archivos principales:
echo - ACTA_ACEPTACION_FINAL.pdf
echo - INDICE_ENTREGA_QA.pdf
echo - Carpeta pdf_comunicacion\*.pdf

endlocal
