#!/usr/bin/env python
"""
Script para compilar archivos de traducción .po a .mo sin necesidad de gettext system tools
"""
import polib
from pathlib import Path

def compile_messages(locale_dir):
    """Compila todos los archivos .po encontrados en el directorio locale"""
    locale_path = Path(locale_dir)
    
    if not locale_path.exists():
        print(f"❌ El directorio {locale_dir} no existe")
        return
    
    po_files = list(locale_path.rglob("*.po"))
    
    if not po_files:
        print("⚠️  No se encontraron archivos .po para compilar")
        return
    
    print(f"🔍 Encontrados {len(po_files)} archivo(s) .po\n")
    
    compiled_count = 0
    for po_file in po_files:
        try:
            po = polib.pofile(str(po_file))
            mo_file = po_file.with_suffix('.mo')
            
            po.save_as_mofile(str(mo_file))
            compiled_count += 1
            print(f"✅ Compilado: {po_file.relative_to(locale_path)} → {mo_file.name}")
            
        except Exception as e:
            print(f"❌ Error compilando {po_file}: {e}")
    
    print(f"\n✨ Compilación completada: {compiled_count}/{len(po_files)} archivos")

if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    locale_dir = base_dir / "locale"
    
    print("=" * 60)
    print("📦 Compilador de Traducciones - Master Inventory")
    print("=" * 60)
    print()
    
    compile_messages(locale_dir)
