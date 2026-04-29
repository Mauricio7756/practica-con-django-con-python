import csv
from openpyxl import Workbook
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / 'empleados_mike' / 'import_templates'
PAIRS = [
    (BASE / 'Empleado_template.csv', BASE / 'Empleado_template.xlsx'),
    (BASE / 'Producto_template.csv', BASE / 'Producto_template.xlsx'),
    (BASE / 'Cliente_template.csv', BASE / 'Cliente_template.xlsx'),
]

for src, dst in PAIRS:
    if not src.exists():
        print(f"No encontrado: {src}")
        continue
    wb = Workbook()
    ws = wb.active
    with src.open(newline='', encoding='utf-8') as fh:
        reader = csv.reader(fh)
        for row in reader:
            ws.append(row)
    wb.save(dst)
    print(f"Creado: {dst}")
