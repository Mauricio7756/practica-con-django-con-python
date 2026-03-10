<!-- markdownlint-disable MD060 -->

# Acta de Pruebas – Internacionalización (i18n)

## 1. Datos generales

- Proyecto: Master Inventory
- Módulo evaluado: Internacionalización (Español / English)
- Fecha: 22 / 02 / 2026
- Entorno: [x] Local  [ ] Staging  [ ] Producción
- Responsable QA: __________________________

---

## 2. Objetivo

Validar que la aplicación soporte cambio de idioma de forma consistente en flujos críticos, módulos de negocio, recuperación de contraseña y herramientas administrativas, sin degradar funcionalidad ni accesibilidad.

---

## 3. Alcance

### Incluido

- Cambio de idioma y persistencia de selección.
- Pantallas de autenticación y recuperación de contraseña.
- Módulos: Empleados, Departamentos, Productos y Ventas.
- Herramienta de correo de prueba para usuarios `staff`.
- Accesibilidad de animaciones (`prefers-reduced-motion`).

### Excluido

- Integraciones externas no configuradas en entorno de prueba.
- Pruebas de carga/performance.

---

## 4. Evidencia técnica base

- `python manage.py check`: [x] OK  [ ] Falla
- `python compile_translations.py`: [x] OK  [ ] Falla
- `python manage.py test empleados_mike -v 1`: [x] OK  [ ] Falla

Detalle de evidencia (logs/capturas):

- `python manage.py check` → System check identified no issues (0 silenced).
- `python compile_translations.py` → Compilación completada: 2/2 archivos.
- `python manage.py test empleados_mike -v 1` → Ran 25 tests ... OK.

---

## 5. Resultados funcionales

### 5.1 Selector de idioma

- [x] Cambio inmediato de idioma en UI.
- [x] Persistencia al navegar entre vistas.
- [x] Retorno correcto al idioma original.

Resultado: [x] Conforme  [ ] No conforme

### 5.2 Autenticación y recuperación de contraseña

- [x] Login/Registro traducidos.
- [x] Reset de contraseña (solicitud, confirmación, completado) traducido.
- [x] Asunto y cuerpo de correo de recuperación correctos por idioma.

Resultado: [x] Conforme  [ ] No conforme

### 5.3 Módulos de negocio

- [x] Empleados (listar/crear/editar/eliminar) traducido.
- [x] Departamentos (crear) traducido.
- [x] Productos (listar/crear/editar/eliminar) traducido.
- [x] Ventas (listar/detalle) traducido.

Resultado: [x] Conforme  [ ] No conforme

### 5.4 Herramienta de correo (staff)

- [x] Visible para staff.
- [x] Restringida para no staff.
- [x] Mensajes de éxito/error traducidos.

Resultado: [x] Conforme  [ ] No conforme

### 5.5 UX y accesibilidad

- [x] Shortcut responsive sin colisión visual en móvil.
- [x] Animaciones respetan `prefers-reduced-motion`.

Resultado: [x] Conforme  [ ] No conforme

---

## 6. Incidencias detectadas

| ID | Descripción | Severidad | Estado | Observaciones |
|----|-------------|-----------|--------|---------------|
| 1  | Sin incidencias bloqueantes detectadas | N/A | Cerrado | Validación técnica completa OK |
| 2  |             |           |        |               |
| 3  |             |           |        |               |

---

## 7. Conclusión

Estado final de pruebas i18n:

- [x] APROBADO
- [ ] APROBADO CON OBSERVACIONES
- [ ] RECHAZADO

Resumen ejecutivo:

La internacionalización se valida técnicamente en entorno local con resultados conformes.

Compilación de traducciones, pruebas automatizadas y controles de accesibilidad sin fallas.

---

## 8. Firmas

- Responsable QA: __________________________   Fecha: ____ / ____ / ______
- Responsable Técnico: _____________________   Fecha: ____ / ____ / ______
- Aprobador de Negocio (opcional): __________   Fecha: ____ / ____ / ______
