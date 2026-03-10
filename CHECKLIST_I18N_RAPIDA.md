<!-- markdownlint-disable MD022 MD029 MD032 -->

# Checklist rápida i18n (2 minutos)

## Preparación (20s)

1. Inicia servidor:

```bash
python manage.py runserver
```

2. Abre `http://127.0.0.1:8000/`.

3. Ten a mano un usuario `staff` para validar herramientas.

---

## Prueba de cambio de idioma (30s)

- Cambia idioma a **English** desde el selector 🌐.
- Confirma que el idioma persiste al navegar (no vuelve solo a español).
- Regresa a **Español** y verifica el mismo comportamiento.

---

## Pantallas críticas a revisar (60s)

### Auth
- Login
- Registro
- Recuperar contraseña
- Confirmar nueva contraseña
- Correo enviado
- Contraseña cambiada

✅ Esperado: títulos, botones, mensajes y textos auxiliares cambian de idioma.

### Gestión
- Home / Dashboard
- Empleados: listar, crear, editar, eliminar
- Departamentos: crear
- Productos: listar, crear, editar, eliminar
- Ventas: listar, detalle

✅ Esperado: encabezados, acciones, estados vacíos, etiquetas y botones cambian de idioma.

### Herramientas (staff)
- `Herramientas → Email de prueba`
- Mensajes de éxito/error

✅ Esperado: formulario y mensajes cambian de idioma.

---

## Validación funcional rápida (10s)

- Ejecuta pruebas:

```bash
python manage.py test empleados_mike -v 1
```

✅ Esperado: test suite en verde.

---

## Si algo no cambia de idioma

1. Recompila traducciones:

```bash
python compile_translations.py
```

2. Reinicia servidor.
3. Haz recarga dura del navegador (`Ctrl + F5`).
