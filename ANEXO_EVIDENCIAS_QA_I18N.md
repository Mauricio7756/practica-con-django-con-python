<!-- markdownlint-disable MD022 MD032 -->

# Anexo de Evidencias QA – i18n

Fecha: 22 / 02 / 2026
Proyecto: Master Inventory
Módulo: Internacionalización (ES/EN)

---

## 1) Evidencia técnica

### 1.1 `manage.py check`
- Resultado esperado: `System check identified no issues (0 silenced)`
- Captura / log:
  - [ ] Adjuntado
  - Ruta/Referencia: ______________________________

### 1.2 `compile_translations.py`
- Resultado esperado: compilación `2/2` archivos `.po -> .mo`
- Captura / log:
  - [ ] Adjuntado
  - Ruta/Referencia: ______________________________

### 1.3 `manage.py test empleados_mike -v 1`
- Resultado esperado: `Ran 25 tests ... OK`
- Captura / log:
  - [ ] Adjuntado
  - Ruta/Referencia: ______________________________

---

## 2) Evidencia funcional por flujo

### 2.1 Selector de idioma
- [ ] Cambio ES -> EN
- [ ] Persistencia entre páginas
- [ ] Cambio EN -> ES
- Evidencia (capturas): ______________________________

### 2.2 Autenticación
- [ ] Login en ES
- [ ] Login en EN
- [ ] Registro en ES/EN
- Evidencia: _________________________________________

### 2.3 Recuperación de contraseña
- [ ] Solicitud de reset en ES
- [ ] Solicitud de reset en EN
- [ ] Correo de recuperación (asunto/cuerpo)
- [ ] Confirmación/completado en ES/EN
- Evidencia: _________________________________________

### 2.4 Módulos de negocio
- [ ] Empleados (listar/crear/editar/eliminar)
- [ ] Departamentos (crear)
- [ ] Productos (listar/crear/editar/eliminar)
- [ ] Ventas (listar/detalle)
- Evidencia: _________________________________________

### 2.5 Herramienta Email (staff)
- [ ] Visible para staff
- [ ] No visible para no-staff
- [ ] Mensajes de éxito/error en ES/EN
- Evidencia: _________________________________________

---

## 3) Evidencia UX y accesibilidad

- [ ] Shortcut staff en móvil sin superposición
- [ ] Shortcut staff ícono solo en móvil
- [ ] Shortcut staff con texto en `sm+`
- [ ] `prefers-reduced-motion` aplicado en auth/shortcuts
- Evidencia: _________________________________________

---

## 4) Referencias de control

- Acta ejecutiva: [ACTA_PRUEBAS_I18N.md](ACTA_PRUEBAS_I18N.md)
- Checklist detallada: [CHECKLIST_QA_I18N.md](CHECKLIST_QA_I18N.md)
- Checklist rápida: [CHECKLIST_I18N_RAPIDA.md](CHECKLIST_I18N_RAPIDA.md)

---

## 5) Cierre

Estado del anexo:
- [ ] Completo
- [ ] Pendiente capturas

Responsable de carga de evidencias: __________________________
Firma: __________________________
