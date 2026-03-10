@echo off
setlocal EnableExtensions EnableDelayedExpansion

cd /d "%~dp0"

echo [1/5] Verificando Pandoc...
where pandoc >nul 2>&1
if errorlevel 1 (
  echo ERROR: Pandoc no esta instalado o no esta en PATH.
  echo Instala con: winget install -e --id JohnMacFarlane.Pandoc
  exit /b 1
)

echo [2/5] Localizando Microsoft Edge...
set "EDGE_EXE=C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE_EXE%" set "EDGE_EXE=C:\Program Files\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE_EXE%" (
  echo ERROR: No se encontro Microsoft Edge.
  exit /b 1
)

echo [3/5] Preparando carpeta de salida...
if not exist "pdf_comunicacion" mkdir "pdf_comunicacion"

echo [4/5] Generando PDFs de comunicacion...
for %%F in (
  "CORREO_EJECUTIVO_QA_I18N.md"
  "CORREO_GERENCIAL_QA_I18N.md"
  "CORREO_CIERRE_5_LINEAS.md"
  "CORREO_CIERRE_5_LINEAS_GERENCIAL.md"
  "CORREO_CIERRE_5_LINEAS_TECNICO.md"
  "MENSAJE_CIERRE_3_LINEAS.md"
  "RESUMEN_EJECUTIVO_QA_I18N.md"
) do (
  if exist "%%~F" (
    pandoc "%%~F" -o "pdf_comunicacion\%%~nF.html" || exit /b 1
    "%EDGE_EXE%" --headless --disable-gpu --print-to-pdf="%CD%\pdf_comunicacion\%%~nF.pdf" "file:///C:/Users/tito/PC/lab_inventario/core_main_inventario/pdf_comunicacion/%%~nF.html"
  ) else (
    echo AVISO: No existe %%~F, se omite.
  )
)

del /q "pdf_comunicacion\*.html" >nul 2>&1

echo [5/5] Listo. PDFs generados en: %CD%\pdf_comunicacion
dir /b "pdf_comunicacion\*.pdf"

endlocal
