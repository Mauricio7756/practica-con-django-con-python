# Guía rápida de exportación PDF

Fecha: 22/02/2026  
Proyecto: Master Inventory

## Requisitos

- Windows con `cmd`
- `pandoc` instalado (verificación: `where pandoc`)
- Microsoft Edge instalado

## Scripts disponibles

- [generar_pdfs_qa.bat](generar_pdfs_qa.bat)
  - Genera:
    - `ACTA_ACEPTACION_FINAL.pdf`
    - `INDICE_ENTREGA_QA.pdf`

- [generar_pdfs_comunicacion.bat](generar_pdfs_comunicacion.bat)
  - Genera PDFs de comunicaciones en carpeta `pdf_comunicacion/`

- [generar_todos_los_pdfs.bat](generar_todos_los_pdfs.bat)
  - Ejecuta QA + comunicación en una sola corrida

## Uso recomendado

1. Abrir `cmd` en la raíz del proyecto.
2. Ejecutar: `generar_todos_los_pdfs.bat`
3. Verificar salida en:
   - raíz del proyecto (`ACTA_ACEPTACION_FINAL.pdf`, `INDICE_ENTREGA_QA.pdf`)
   - carpeta `pdf_comunicacion/`

## Solución de problemas

- Si aparece error por Pandoc:
  - instalar con `winget install -e --id JohnMacFarlane.Pandoc`
- Si Edge no se encuentra:
  - instalar Microsoft Edge o ajustar ruta en los `.bat`
- Mensajes de consola de Edge tipo `ERR_ABORTED`:
  - son informativos; si los PDFs se crean, el proceso es válido.
