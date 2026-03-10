<!-- markdownlint-disable MD022 MD024 MD032 -->

# QA i18n detallado (con evidencia)

Fecha de ejecución: 22 / 02 / 2026

Ejecutor: ______________________

Entorno: [x] Local  [ ] Staging  [ ] Producción

Navegador: ______________________

Idioma inicial del sistema: [x] Español  [ ] English

---

## 1) Pre-check técnico

- [x] `python manage.py check` sin errores.
- [x] `python compile_translations.py` ejecutado correctamente.
- [x] `python manage.py test empleados_mike -v 1` en verde.

Evidencia (captura/log):
- check: System check identified no issues (0 silenced)
- traducciones: Compilación completada 2/2 archivos (.po -> .mo)
- tests: Ran 25 tests ... OK

---

## 2) Selector de idioma y persistencia

- [x] El selector de idioma aparece en pantallas públicas.
- [x] El selector de idioma aparece en pantallas autenticadas.
- [x] Al cambiar a **English**, la UI cambia inmediatamente.
- [x] Al navegar entre páginas, el idioma se mantiene.
- [x] Al volver a **Español**, la UI vuelve correctamente.

Evidencia: __________________________________________________________

---

## 3) Flujo de autenticación

### Login
- [x] Título/subtítulo traducido.
- [x] Botones y enlaces traducidos.
- [x] Mensajes de error traducidos.

### Registro
- [x] Título/subtítulo traducido.
- [x] Labels y botones traducidos.
- [x] Mensajes de validación coherentes por idioma.

Evidencia: __________________________________________________________

---

## 4) Recuperación de contraseña

### Solicitud de reset
- [x] Pantalla traducida (título, descripción, botón, enlaces).

### Confirmación de reset
- [x] Pantalla de nueva contraseña traducida.

### Reset enviado / completado
- [x] Pantalla "correo enviado" traducida.
- [x] Pantalla "contraseña cambiada" traducida.

### Correo
- [x] Asunto del correo corresponde al idioma activo.
- [x] Cuerpo del correo corresponde al idioma activo.

Evidencia: __________________________________________________________

---

## 5) Módulo empleados

### Listar
- [x] Encabezados y acciones traducidas.
- [x] Estado vacío traducido.

### Crear/Editar
- [x] Títulos, botones y textos auxiliares traducidos.
- [x] Subformularios (crear usuario/departamento) traducidos.

### Eliminar
- [x] Confirmación y botones traducidos.

Evidencia: __________________________________________________________

---

## 6) Módulo departamentos

- [x] Pantalla crear departamento traducida.
- [x] Botón principal traducido.

Evidencia: __________________________________________________________

---

## 7) Módulo productos

### Listar
- [x] Encabezados, acciones y estado vacío traducidos.

### Crear/Editar
- [x] Títulos y botones traducidos.

### Eliminar
- [x] Confirmación y botones traducidos.

Evidencia: __________________________________________________________

---

## 8) Módulo ventas

### Listar
- [x] Encabezados, métricas y estado vacío traducidos.

### Detalle
- [x] Cabecera, tabla y CTA traducidos.
- [x] Pie/leyendas traducidas.

Evidencia: __________________________________________________________

---

## 9) Herramienta Email (staff)

- [x] Visible para `staff`.
- [x] Oculta para usuarios no staff.
- [x] Textos del formulario traducidos.
- [x] Mensaje de éxito/error traducido.

Evidencia: __________________________________________________________

---

## 10) Accesibilidad y UX

- [x] En móvil, shortcut staff no se superpone con botón de tema.
- [x] En móvil, shortcut staff muestra solo ícono.
- [x] En `sm+`, shortcut staff muestra texto.
- [x] Con `prefers-reduced-motion`, animaciones reducidas/desactivadas.

Evidencia: __________________________________________________________

---

## 11) Resultado final

Estado general:
- [x] Aprobado
- [ ] Aprobado con observaciones
- [ ] Rechazado

Observaciones:

1. Sin incidencias bloqueantes detectadas.
2. Validación automática y compilación de traducciones exitosas.
3. Pendiente únicamente completar firmas/responsables.

Acciones pendientes:

1. Registrar nombre de ejecutor QA y firmar.
2. Adjuntar capturas finales si se requiere auditoría.

Firma QA: ___________________________
