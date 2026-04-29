Instrucciones de uso - plantillas para Import en Django Admin (import_export)

Archivos incluidos:
- Empleado_template.csv
- Producto_template.csv
- Cliente_template.csv

Notas importantes:
- Campos FK: para `user` y `departamento` en `Empleado` puedes usar el `username` y el `nombre` del `Departamento` respectivamente. Asegúrate que los valores existan en la BD o adapta la columna a IDs.
- `fecha_inicio` suele ser auto-creado; inclúyelo solo si deseas asignar fechas específicas.
- Para imágenes (`imagen` en `Producto`) importa la ruta relativa a `MEDIA_ROOT` o deja vacío y súbelas manualmente después.
- Formatos válidos: CSV (sep=","), XLSX (si quieres crear uno, puedo generarlo).

Cómo usar:
1. Entra a Django Admin → modelo deseado → `Import`.
2. Sube el CSV y revisa la previsualización.
3. Corrige errores y confirma la importación.

Si quieres que genere versiones XLSX de estas plantillas, dime y las creo.
