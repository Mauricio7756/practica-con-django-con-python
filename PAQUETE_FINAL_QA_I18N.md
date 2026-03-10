<!-- markdownlint-disable MD022 MD032 -->

# Paquete Final QA – Internacionalización (i18n)

## 1) Resumen ejecutivo

Proyecto: Master Inventory  
Fecha de cierre: 22 / 02 / 2026  
Ámbito: Internacionalización ES/EN, recuperación de contraseña, herramienta de correo staff, accesibilidad de movimiento y ajustes responsive.

Resultado general: **APROBADO**

---

## 2) Estado técnico validado

- `python manage.py check` → OK (sin issues)
- `python compile_translations.py` → OK (2/2 `.po -> .mo`)
- `python manage.py test empleados_mike -v 1` → OK (`Ran 25 tests`)

---

## 3) Cobertura funcional validada

### Selector de idioma
- Cambio ES/EN operativo
- Persistencia de idioma entre pantallas

### Autenticación y recuperación de contraseña
- Login/Registro traducidos
- Flujo completo de reset (solicitud, confirmación, completado)
- Plantillas de correo de recuperación bilingües

### Módulos de negocio
- Empleados, Departamentos, Productos y Ventas con cobertura i18n ampliada

### Herramienta de correo (staff)
- Acceso restringido por rol
- Mensajes de éxito/error internacionalizados

### UX/Accesibilidad
- Shortcut staff responsive (ícono en móvil, texto en `sm+`)
- Respeto de `prefers-reduced-motion` en auth y accesos rápidos

---

## 4) Entregables generados

- Acta ejecutiva: [ACTA_PRUEBAS_I18N.md](ACTA_PRUEBAS_I18N.md)
- Checklist QA detallada: [CHECKLIST_QA_I18N.md](CHECKLIST_QA_I18N.md)
- Checklist rápida: [CHECKLIST_I18N_RAPIDA.md](CHECKLIST_I18N_RAPIDA.md)
- Anexo de evidencias: [ANEXO_EVIDENCIAS_QA_I18N.md](ANEXO_EVIDENCIAS_QA_I18N.md)
- Guía de entorno/email: [README_ENV.md](README_ENV.md)

---

## 5) Cierre y firma

Estado final del paquete:
- [x] Técnico validado
- [x] Funcional validado
- [x] Documentación completa
- [ ] Evidencia visual adjunta (capturas)

Responsable QA: __________________________  
Responsable técnico: _____________________  
Fecha de firma: ____ / ____ / ______
