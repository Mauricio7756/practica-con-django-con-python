# 🚀 Guía Rápida - Probar el Sistema de Cambio de Idioma

## Pasos para Probar

### 1. Iniciar el Servidor
```bash
cd c:\Users\tito\PC\lab_inventario\core_main_inventario
python manage.py runserver
```

### 2. Abrir el Navegador
Visita: **http://127.0.0.1:8000/**

### 3. Probar el Cambio de Idioma

#### En la Página Principal (index.html):
1. Busca el menú desplegable con el ícono de globo 🌐 en el navbar superior derecho
2. Haz clic en él
3. Verás las opciones:
   - **Español** (seleccionado por defecto)
   - **English**
4. Selecciona "English"
5. La página se recargará y verás los textos en inglés:
   - "Bienvenido" → "Welcome"
   - "Inventario" → "Inventory"
   - "Equipo" → "Team"
   - "Ventas" → "Sales"
   - "Hardware" → "Hardware"
   - "Componentes registrados" → "Registered components"
   - etc.

#### En Páginas de Login/Registro:
1. Ve a **Login** o **Registro**
2. Verás el selector de idioma debajo del título principal
3. Cambia el idioma
4. Los nombres de los módulos cambiarán:
   - "Access Control System" → "Sistema de Control de Acceso"

#### En Páginas de Empleados/Productos/Ventas:
1. Navega a cualquiera de estas páginas
2. En el header (parte superior), junto a los botones de acción
3. Verás el selector con ícono de globo
4. Cambia el idioma y observa los cambios

## 🎯 Qué Textos Están Traducidos

**Actualmente traducidos en index.html:**
- ✅ Navegación: Inventario, Equipo, Ventas, Iniciar Sesión, Registrarse, Cerrar Sesión
- ✅ Bienvenida: "Bienvenido"
- ✅ Cards: Hardware, Equipo, Ventas
- ✅ Descripciones: "Componentes registrados", "Personal activo"
- ✅ Botones: "Agregar Stock", "Gestionar Staff", "Ver Detalles"

**Otros textos traducidos (disponibles en django.po):**
- Nombres de campos de formularios
- Botones de acción (Guardar, Cancelar, Eliminar, Editar)
- Mensajes del sistema
- Nombres de módulos

## 📝 Para Traducir Más Páginas

Para que otras páginas también cambien de idioma, necesitas:

### 1. Agregar `{% load i18n %}` al inicio del template
```django
{% load i18n %}
```

### 2. Envolver textos con `{% trans %}`
```django
<!-- Antes -->
<h1>Nuevo Producto</h1>

<!-- Después -->
<h1>{% trans "Nuevo Producto" %}</h1>
```

### 3. Para textos con variables, usar `{% blocktrans %}`
```django
{% blocktrans with nombre=producto.nombre %}
Editando: {{ nombre }}
{% endblocktrans %}
```

### 4. Agregar la traducción al archivo django.po
Edita: `locale/en/LC_MESSAGES/django.po`
```po
msgid "Nuevo Producto"
msgstr "New Product"
```

### 5. Recompilar traducciones
```bash
python compile_translations.py
```

### 6. Recargar el servidor
```bash
Ctrl + C  # Detener servidor
python manage.py runserver  # Reiniciar
```

## 🐛 Solución de Problemas

### El idioma no cambia
- Verifica que hayas agregado `{% load i18n %}` al inicio del template
- Asegúrate de usar `{% trans "texto" %}` alrededor de los textos
- Recompila las traducciones: `python compile_translations.py`
- Reinicia el servidor

### Error "Can't find msgfmt"
- No te preocupes, usa el script personalizado: `python compile_translations.py`
- Este script no requiere GNU Gettext

### El selector no aparece
- Verifica que hayas incluido el archivo correcto:
  - Bootstrap: `{% include 'includes/language_selector_bootstrap.html' %}`
  - Tailwind: `{% include 'includes/language_selector.html' %}`

### Las traducciones no se actualizan
1. Edita el archivo `.po`
2. Ejecuta: `python compile_translations.py`
3. Reinicia el servidor con `Ctrl + C` y luego `python manage.py runserver`
4. Recarga la página en el navegador con `Ctrl + F5` (forzar recarga)

## 📸 Ejemplo de Uso

```
Usuario en la página principal:
1. Ve "Inventario" en el menú
2. Hace clic en el selector de idioma (globo)
3. Selecciona "English"
4. Ahora ve "Inventory" en el menú
5. La preferencia se guarda durante toda su sesión
6. Todas las páginas (que tengan {% trans %}) mostrarán textos en inglés
```

## 🔄 Volver al Español

Simplemente abre el selector de idioma nuevamente y selecciona "Español".

## 🌟 Ventajas del Sistema

1. **No requiere recarga manual** - La página se recarga automáticamente
2. **Persistente** - El idioma se mantiene durante toda la sesión
3. **Fácil de extender** - Solo edita los archivos `.po` y recompila
4. **Sin dependencias de Windows** - Usa el script `compile_translations.py`
5. **Integrado perfectamente** - Los selectores están en todas las páginas importantes

---

¡Disfruta del sistema multiidioma! 🌍
