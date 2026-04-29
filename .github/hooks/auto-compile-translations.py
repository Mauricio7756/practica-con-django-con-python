#!/usr/bin/env python
"""
Hook script para compilar traducciones automáticamente después de editar archivos .po
Se ejecuta en evento PostToolUse cuando se detectan cambios en locale/**/*.po
"""

import json
import sys
import subprocess
import os
from pathlib import Path

def check_po_files_modified(tool_result):
    """
    Verifica si se editó algún archivo .po en el resultado de la herramienta.
    Extrae información del JSON recibido por stdin.
    """
    try:
        # Si la herramienta fue replace_string_in_file, edit_notebook_file, o similar
        if "filePath" in tool_result or "path" in tool_result:
            file_path = tool_result.get("filePath") or tool_result.get("path", "")
            if file_path.endswith(".po"):
                return True
        
        # Si es create_file
        if "filePath" in tool_result and tool_result["filePath"].endswith(".po"):
            return True
            
        return False
    except Exception:
        return False

def compile_translations():
    """
    Ejecuta python compile_translations.py si existi(e.
    """
    script_path = Path(__file__).parent.parent.parent / "compile_translations.py"
    
    if not script_path.exists():
        return {
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "systemMessage": "⚠️ compile_translations.py no encontrado en raíz del proyecto"
            }
        }
    
    try:
        # Ejecutar compilación de traducciones silenciosamente
        result = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            timeout=30,
            cwd=str(script_path.parent)
        )
        
        if result.returncode == 0:
            return {
                "hookSpecificOutput": {
                    "hookEventName": "PostToolUse",
                    "systemMessage": "✅ Traducciones compiladas automáticamente (compile_translations.py ejecutado)"
                }
            }
        else:
            stderr = result.stderr.decode() if result.stderr else "Error desconocido"
            return {
                "hookSpecificOutput": {
                    "hookEventName": "PostToolUse",
                    "systemMessage": f"⚠️ Error compilando traducciones: {stderr[:200]}"
                }
            }
    except subprocess.TimeoutExpired:
        return {
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "systemMessage": "⚠️ Timeout compilando traducciones (>30s)"
            }
        }
    except Exception as e:
        return {
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "systemMessage": f"⚠️ Error ejecutando compilación: {str(e)[:200]}"
            }
        }

def main():
    """
    Lee JSON desde stdin, detecta si se editó .po, y compila si es necesario.
    """
    try:
        # Leer input JSON del hook
        input_data = json.load(sys.stdin)
        tool_result = input_data.get("toolResult", {})
        
        # Detectar si se modificó archivo .po
        if check_po_files_modified(tool_result):
            output = compile_translations()
        else:
            # No hacer nada si no fue un .po
            output = {
                "hookSpecificOutput": {
                    "hookEventName": "PostToolUse"
                }
            }
        
        # Enviar respuesta JSON a stdout
        json.dump(output, sys.stdout)
        sys.exit(0)
        
    except json.JSONDecodeError:
        # Si no hay JSON válido, pasar silenciosamente
        json.dump({
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse"
            }
        }, sys.stdout)
        sys.exit(0)
    except Exception as e:
        json.dump({
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "systemMessage": f"⚠️ Hook error: {str(e)}"
            }
        }, sys.stdout)
        sys.exit(0)

if __name__ == "__main__":
    main()
