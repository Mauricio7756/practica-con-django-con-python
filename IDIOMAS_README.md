# Sistema de Cambio de Idioma - Master Inventory

## 🌍 Funcionalidades Implementadas

El sistema ahora soporta **múltiples idiomas** y permite a los usuarios cambiar entre:
- 🇪🇸 **Español** (idioma por defecto)
- 🇬🇧 **English** (inglés)

## 📍 Ubicación de los Selectores de Idioma

Los selectores de idioma se encuentran en:

1. **Página Principal (index.html)**: En el navbar superior (menú desplegable con ícono de globo)
2. **Páginas de Empleados**: En el header junto al botón "Nuevo Empleado"
3. **Páginas de Productos**: En el header junto al botón "Nuevo Producto"
4. **Páginas de Ventas**: En el header junto al botón "Volver"
5. **Login**: Debajo del título principal
6. **Registro**: Debajo del título principal

## 🎨 Diseño del Selector

- **Bootstrap (index.html)**: Menú desplegable con ícono de globo integrado en el navbar
- **Tailwind (otras páginas)**: Selector con ícono de globo y estilo tech/hardware

## ⚙️ Configuración Realizada

### 1. Settings.py
```python
LANGUAGE_CODE = 'es'  # Idioma por defecto
LANGUAGES = [
    ('es', 'Español'),
    ('en', 'English'),
]
LOCALE_PATHS = [BASE_DIR / 'locale']
```

### 2. Middleware
Se agregó `django.middleware.locale.LocaleMiddleware` para detectar y cambiar el idioma.

### 3. URLs
Se agregó la ruta `i18n/` para manejar el cambio de idioma.

### 4. Archivos de Traducción
- **Ubicación**: `locale/en/LC_MESSAGES/django.po` y `django.mo`
- **Idiomas**: Español (es) e Inglés (en)

## 🔄 Cómo Funciona

1. El usuario selecciona un idioma del desplegable
2. Se envía un formulario POST a `/i18n/setlang/`
3. Django guarda la preferencia en la sesión del usuario
4. La página se recarga con el nuevo idioma

## 📝 Agregar Más Traducciones

### Método Manual (Recomendado para Windows)

1. Edita el archivo `locale/en/LC_MESSAGES/django.po`
2. Agrega o modifica las traducciones siguiendo el formato:
   ```po
   msgid "Texto en español"
   msgstr "Text in English"
   ```

3. Compila las traducciones ejecutando:
   ```bash
   python compile_translations.py
   ```

### Método con Gettext (Requiere instalación adicional)

Si tienes GNU Gettext instalado:

1. Marca textos para traducción en templates:
   ```django
   {% load i18n %}
   {% trans "Texto a traducir" %}
   ```

2. Genera los archivos de traducción:
   ```bash
   python manage.py makemessages -l en
   ```

3. Edita los archivos `.po` generados

4. Compila:
   ```bash
   python manage.py compilemessages
   ```

## 📦 Instalar Gettext en Windows (Opcional)

Para usar los comandos nativos de Django:

1. **Con Chocolatey**:
   ```bash
   choco install gettext
   ```

2. **Descarga manual**:
   - Descarga desde: https://mlocati.github.io/articles/gettext-iconv-windows.html
   - Agrega a PATH: `C:\Program Files\gettext\bin`

## 🎯 Traducciones Incluidas

El archivo `django.po` incluye traducciones para:
- ✅ Navegación (Inventario, Equipo, Ventas, etc.)
- ✅ Botones de acción (Guardar, Cancelar, Eliminar, etc.)
- ✅ Formularios (Usuario, Contraseña, Email, etc.)
- ✅ Mensajes del sistema
- ✅ Nombres de módulos

## 🌐 Agregar Más Idiomas

Para agregar otro idioma (por ejemplo, francés):

1. Edita `settings.py`:
   ```python
   LANGUAGES = [
       ('es', 'Español'),
       ('en', 'English'),
       ('fr', 'Français'),  # Nuevo idioma
   ]
   ```

2. Crea la estructura de directorios:
   ```
   locale/
   └── fr/
       └── LC_MESSAGES/
           └── django.po
   ```

3. Copia el contenido de `locale/en/LC_MESSAGES/django.po`

4. Traduce los textos al francés

5. Compila con: `python compile_translations.py`

## 🚀 Probar el Sistema

1. Inicia el servidor: `python manage.py runserver`
2. Abre http://127.0.0.1:8000
3. Busca el selector de idioma en el navbar
4. Cambia entre Español e English
5. Observa cómo el idioma de la interfaz cambia automáticamente

## 📱 Persistencia del Idioma

- El idioma seleccionado se guarda en la **sesión del usuario**
- Se mantiene entre páginas durante la sesión
- Si el usuario cierra sesión, vuelve al idioma por defecto (español)

## 🛠️ Herramientas Creadas

### compile_translations.py
Script personalizado para compilar traducciones sin necesidad de GNU Gettext:
```bash
python compile_translations.py
```

Este script:
- ✅ Busca todos los archivos `.po` en el directorio `locale/`
- ✅ Los compila a archivos `.mo` (formato binario que usa Django)
- ✅ Muestra un resumen del proceso
- ✅ Funciona en Windows sin dependencias adicionales

## 🎨 Personalización del Selector

Los selectores de idioma están en archivos separados para facilitar su modificación:

- `templates/includes/language_selector.html` - Para páginas con Tailwind
- `templates/includes/language_selector_bootstrap.html` - Para páginas con Bootstrap

Puedes editar estos archivos para cambiar:
- Estilos CSS
- Posición del ícono
- Colores
- Tamaño del selector

## 💡 Tips

1. **Traducciones parciales**: Si no traduces un texto, se mostrará en el idioma original (español)
2. **Recargar automáticamente**: El selector incluye JavaScript para recargar la página automáticamente
3. **Testing**: Prueba todos los módulos (Empleados, Productos, Ventas) en ambos idiomas
4. **Performance**: Las traducciones compiladas (`.mo`) son muy rápidas, no afectan el rendimiento

---

¿Necesitas más idiomas o traducciones específicas? ¡Solo actualiza los archivos `.po` y vuelve a compilar!
