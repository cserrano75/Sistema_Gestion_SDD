# Plan Técnico: Reestructuración de Arquitectura

Este plan detalla los pasos para organizar el proyecto `Sistema_Gestion_SDD` siguiendo los principios de la Constitución.

## 1. Estructura de Directorios a Crear
Se crearán las siguientes carpetas:
- `database/`: Conexión y sesión de base de datos.
- `models/`: Definiciones de tablas SQLAlchemy.
- `routes/`: Endpoints de FastAPI.
- `services/`: Lógica de negocio.
- `templates/`: Vistas HTML (Jinja2).
- `static/`: Archivos CSS, JS e imágenes.

## 2. Pasos de Refactorización

### Paso 1: Capa de Base de Datos
- Crear `database/connection.py`.
- Mover la configuración de `engine`, `SessionLocal`, `Base` y `get_db` desde `database.py`.
- Eliminar el archivo original `database.py`.

### Paso 2: Capa de Modelos
- Crear `models/definitions.py`.
- Mover las clases `Usuario`, `Responsable`, `Contacto` y `Proyecto` desde `models.py`.
- Actualizar la importación de `Base` para que apunte a `database.connection`.
- Eliminar el archivo original `models.py`.

### Paso 3: Inicialización de FastAPI
- Refactorizar `main.py` para que sirva como punto de entrada.
- Configurar Jinja2 y archivos estáticos.
- Crear una ruta inicial de prueba en `routes/home.py` (opcional, o directamente en `main.py` por ahora).

### Paso 4: Actualización de Scripts de Utilidad
- Actualizar los imports en:
    - `crear_tablas.py`
    - `listar_tablas.py`
    - `migrar_datos.py`
    - `probar_conexion.py`
    - `probar_consultas.py`

## 3. Verificación
1. Ejecutar `probar_conexion.py` para asegurar que la conexión sigue activa.
2. Ejecutar `probar_consultas.py` para validar que los modelos se cargan correctamente.
3. Iniciar `main.py` (FastAPI) y verificar acceso básico.

## 4. Archivos a Modificar/Crear
- `database/connection.py` (NUEVO)
- `models/definitions.py` (NUEVO)
- `main.py` (MODIFICADO)
- Scripts de utilidad (MODIFICADOS)
