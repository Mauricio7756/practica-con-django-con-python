@echo off
setlocal

cd /d "%~dp0"

echo [1/4] Verificando Pandoc...
where pandoc >nul 2>&1
if errorlevel 1 (
  echo ERROR: Pandoc no esta instalado o no esta en PATH.
  echo Instala con: winget install -e --id JohnMacFarlane.Pandoc
  exit /b 1
)

echo [2/4] Generando HTML intermedio...
pandoc ACTA_ACEPTACION_FINAL.md -o ACTA_ACEPTACION_FINAL.html || exit /b 1
pandoc INDICE_ENTREGA_QA.md -o INDICE_ENTREGA_QA.html || exit /b 1

echo [3/4] Buscando Edge para exportar PDF...
set "EDGE_EXE=C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE_EXE%" set "EDGE_EXE=C:\Program Files\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE_EXE%" (
  echo ERROR: No se encontro Microsoft Edge.
  echo Puedes exportar manualmente desde los HTML generados.
  exit /b 1
)

echo [4/4] Generando PDFs...
"%EDGE_EXE%" --headless --disable-gpu --print-to-pdf="%CD%\ACTA_ACEPTACION_FINAL.pdf" "file:///C:/Users/tito/PC/lab_inventario/core_main_inventario/ACTA_ACEPTACION_FINAL.html"
"%EDGE_EXE%" --headless --disable-gpu --print-to-pdf="%CD%\INDICE_ENTREGA_QA.pdf" "file:///C:/Users/tito/PC/lab_inventario/core_main_inventario/INDICE_ENTREGA_QA.html"

echo Listo. PDFs generados en:
echo - %CD%\ACTA_ACEPTACION_FINAL.pdf
echo - %CD%\INDICE_ENTREGA_QA.pdf

endlocal
