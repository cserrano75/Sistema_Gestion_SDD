# Especificación: Reestructuración de Arquitectura según Constitución

## 1. Contexto y Objetivos
El proyecto actualmente tiene una estructura plana en la raíz. Según la Sección 3 de la Constitución, el código debe organizarse en capas independientes para mejorar la mantenibilidad y escalabilidad.

El objetivo es migrar los componentes actuales (`database.py`, `models.py`, `main.py`) a una estructura de directorios modular.

## 2. Requerimientos Funcionales
- Mantener la funcionalidad actual de conexión a PostgreSQL (Neon Cloud).
- Mantener la integridad de los modelos de datos existentes.
- Asegurar que la aplicación FastAPI siga funcionando correctamente tras la migración.

## 3. Requerimientos Técnicos (No Funcionales)
- **Organización de Archivos:**
    - `database/database_config.py` (proveniente de `database.py`).
    - `models/` (contendrá los modelos de `models.py`).
    - `routes/` (contendrá los endpoints definidos actualmente en `main.py`).
    - `services/` (lógica de negocio extraída, si aplica).
    - `templates/` y `static/` (directorios para frontend).
- **Tipado:** Uso obligatorio de *type hints* en todas las nuevas firmas.
- **Idioma:** Nombres y comentarios en español.

## 4. Restricciones
- No romper la conexión con la base de datos en la nube.
- Seguir estrictamente los principios KISS y YAGNI.

## 5. Criterios de Aceptación
- La aplicación `main.py` (refactorizada) se ejecuta sin errores.
- Las consultas de prueba (`probar_consultas.py`) funcionan importando los modelos desde la nueva ubicación.
- No hay código SQL crudo fuera de la capa de datos.
