# Constitución del Proyecto: Sistema_Gestion_SDD

## 1. Propósito y Alcance
Sistema de gestión comercial y operativa conectado a base de datos centralizada en la nube. El diseño y funcionamiento del sistema deben priorizar siempre la **simplicidad de uso para el usuario**, ofreciendo **pantallas limpias, directas e intuitivas** que reduzcan la fricción operativa diaria. Este documento establece los estándares técnicos obligatorios para cualquier desarrollo en este repositorio.

## 2. Stack Tecnológico Oficial
- **Lenguaje:** Python 3.14+ (uso obligatorio de *type hints* en firmas de funciones y métodos).
- **Base de Datos:** PostgreSQL (Neon Cloud) mediante ORM SQLAlchemy. No se permite escribir consultas SQL crudas dispersas fuera de la capa de datos.
- **Backend Web:** FastAPI (ligero y directo), sirviendo vistas HTML renderizadas en servidor mediante Jinja2.
- **Frontend e Interfaz:** HTML5, HTMX para interactividad dinámica sin recargas y Tailwind CSS (o CSS limpio) con enfoque *mobile-first* para garantizar diseño moderno, profesional y 100% responsivo en escritorio y móviles.
- **Dependencias:** Prohibido introducir frameworks frontend pesados (React, Angular, Vue) o librerías adicionales sin aprobación explícita previa.

## 3. Principios de Arquitectura
- **Simplicidad y Cero Sobreingeniería (KISS / YAGNI):** Implementar siempre la solución más directa, legible y mantenible que resuelva el requerimiento actual. Prohibido introducir patrones de diseño complejos, capas de abstracción innecesarias o generalizaciones prematuras para escenarios futuros que no han sido solicitados.
- **Separación de Responsabilidades:** El código debe organizarse en capas independientes:
    - `database/`: Configuración de motor, sesiones y conexión a PostgreSQL.
    - `models/`: Definición de entidades y mapeo ORM (SQLAlchemy).
    - `services/`: Lógica de negocio, validaciones y reglas operativas.
    - `routes/` (o `controllers/`): Endpoints HTTP de FastAPI que conectan las peticiones web con los servicios.
    - `templates/` and `static/`: Vistas HTML responsivas, parciales HTMX y estilos visuales.
- **Modularidad:** Evitar archivos monolíticos; cada módulo debe tener una responsabilidad única y clara.

## 4. Seguridad e Integridad de Datos
- **Gestión de Secretos:** Toda credencial, URL de conexión o clave API debe cargarse exclusivamente mediante variables de entorno (`.env`). Prohibido escribir credenciales en el código fuente.
- **Manejo de Sesiones:** Toda operación contra PostgreSQL debe garantizar el cierre seguro de la sesión (`try/except/finally` o *context managers*) y hacer *rollback* explícito ante cualquier error de transacción.

## 5. Estándares de Calidad y Código
- **Idioma:** Nombres de variables, funciones y comentarios en español (manteniendo consistencia con los nombres de tablas/columnas existentes en la base de datos), con *docstrings* breves en clases y funciones principales.
- **Manejo de Errores:** Nunca silenciar excepciones (`except: pass`). Todo error debe registrarse o informarse de manera controlada.
- **Verificación:** Toda nueva funcionalidad debe incluir pruebas o un script de verificación funcional antes de considerarse terminada.

## 6. Gobernanza Spec-Driven Development
- Ninguna funcionalidad se implementa directamente sin pasar por el ciclo: Especificación (`spec.md`) -> Plan Técnico (`plan.md`) -> Tareas (`tasks.md`).
- Si un requerimiento es ambiguo o entra en conflicto con esta Constitución, el asistente debe detenerse y solicitar aclaración antes de generar código.

**Version**: 1.0.0 | **Ratified**: 2024-05-20 | **Last Amended**: 2024-05-20

