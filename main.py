from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

# Importar el router de usuarios
from routes import usuarios

app = FastAPI(
    title="Sistema de Gestión SDD",
    description="Sistema de gestión comercial y operativa",
    version="1.0.0"
)

# Incluir el router de usuarios
app.include_router(usuarios.router)

# Configuración de archivos estáticos y plantillas
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """
    Ruta principal que renderiza la página de inicio.
    """
    return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={"titulo": "Bienvenido al Sistema de Gestión SDD"},
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
