<!-- markdownlint-disable MD022 MD029 MD032 -->

# Configuración de entorno (.env) para correo y recuperación de contraseña

Esta guía te ayuda a dejar funcionando el envío de correos en desarrollo y producción.

## 1) Archivos disponibles

- [\.env.dev.example](.env.dev.example): desarrollo local (correo en consola).
- [\.env.prod.example](.env.prod.example): producción con SMTP real.
- [\.env.example](.env.example): plantilla general SMTP.

## 2) Desarrollo local (rápido)

1. Copia:

```bash
copy .env.dev.example .env
```

2. Inicia servidor:

```bash
python manage.py runserver
```

3. Solicita recuperación de contraseña desde la pantalla de login.

4. Revisa la terminal: ahí aparecerá el correo (porque usa backend de consola).

## 3) Producción / SMTP real

1. Copia:

```bash
copy .env.prod.example .env
```

2. Edita los valores reales:

- `EMAIL_HOST`
- `EMAIL_PORT`
- `EMAIL_HOST_USER`
- `EMAIL_HOST_PASSWORD`
- `EMAIL_USE_TLS` / `EMAIL_USE_SSL`
- `DEFAULT_FROM_EMAIL`

3. Reinicia tu aplicación Django.

## 4) Ejemplo Gmail

Usa **App Password** (no contraseña normal).

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=tu_correo@gmail.com
EMAIL_HOST_PASSWORD=tu_app_password
EMAIL_USE_TLS=True
EMAIL_USE_SSL=False
DEFAULT_FROM_EMAIL=Master Inventory <noreply@masterinventory.com>
```

## 5) Ejemplo Outlook / Microsoft 365

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.office365.com
EMAIL_PORT=587
EMAIL_HOST_USER=tu_correo@outlook.com
EMAIL_HOST_PASSWORD=tu_password_o_app_password
EMAIL_USE_TLS=True
EMAIL_USE_SSL=False
DEFAULT_FROM_EMAIL=Master Inventory <noreply@masterinventory.com>
```

## 6) Prueba rápida de envío

Con `.env` ya configurado:

```bash
python manage.py shell
```

Luego en el shell:

```python
from django.core.mail import send_mail
send_mail(
    "Prueba SMTP",
    "Si recibes este correo, SMTP está bien configurado.",
    None,
    ["tu_destino@correo.com"],
    fail_silently=False,
)
```

## 7) Seguridad

- No subas `.env` al repositorio.
- Ya está protegido en [\.gitignore](.gitignore).
- Usa credenciales de app (App Password) cuando el proveedor lo recomiende.
