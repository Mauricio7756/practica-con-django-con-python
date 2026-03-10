@echo off
setlocal EnableExtensions

cd /d "%~dp0"

echo ========================================
echo   CIERRE TOTAL - MASTER INVENTORY
echo ========================================

set "PY=python"
if exist "..\Scripts\python.exe" set "PY=..\Scripts\python.exe"

echo.
echo [1/4] Verificacion Django (manage.py check)
%PY% manage.py check
if errorlevel 1 (
  echo ERROR: Fallo en manage.py check
  exit /b 1
)

echo.
echo [2/4] Smoke tests criticos
%PY% manage.py test empleados_mike.tests.AuthFlowTests empleados_mike.tests.UserRegistrationAndPasswordResetTests empleados_mike.tests.TestEmailToolTests -v 1
if errorlevel 1 (
  echo ERROR: Fallo en smoke tests
  exit /b 1
)

echo.
echo [3/4] Generacion de PDFs (QA + comunicacion)
if not exist "generar_todos_los_pdfs.bat" (
  echo ERROR: No existe generar_todos_los_pdfs.bat
  exit /b 1
)
call "generar_todos_los_pdfs.bat"
if errorlevel 1 (
  echo ERROR: Fallo en generacion de PDFs
  exit /b 1
)

echo.
echo [4/4] Resumen de artefactos finales
dir /b ACTA_ACEPTACION_FINAL.pdf INDICE_ENTREGA_QA.pdf
dir /b pdf_comunicacion\*.pdf

echo.
echo ========================================
echo   CIERRE COMPLETO: OK
echo ========================================

endlocal
