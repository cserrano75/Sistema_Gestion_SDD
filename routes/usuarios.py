from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database.connection import get_db
from models.definitions import Usuario

router = APIRouter(prefix="/usuarios", tags=["usuarios"])
templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def listar_usuarios(request: Request, db: Session = Depends(get_db)):
    """
    Lista todos los usuarios registrados y renderiza la vista de administración.
    """
    try:
        usuarios = db.query(Usuario).all()
        mensaje = None
        tipo_mensaje = None
    except Exception as e:
        usuarios = []
        mensaje = f"Error al conectar con la base de datos: {str(e)}"
        tipo_mensaje = "error"

        return templates.TemplateResponse(
        name="admin_usuarios.html",
        context={
            "request": request,
            "usuarios": usuarios,
            "mensaje": mensaje,
            "tipo_mensaje": tipo_mensaje
        }
    )


@router.post("/", response_class=HTMLResponse)
async def crear_usuario(
    request: Request,
    username: str = Form(...),
    password_hash: str = Form(...),
    rol: str = Form(None),
    activo: bool = Form(False),
    db: Session = Depends(get_db)
):
    """
    Crea un nuevo usuario validando que no exista previamente (username único).
    Muestra el resultado en el panel inferior de la vista.
    """
    usuarios = db.query(Usuario).all()
    
        # Validar campos vacíos
    if not username.strip() or not password_hash.strip():
        return templates.TemplateResponse(
            name="admin_usuarios.html",
            context={
                "request": request,
                "usuarios": usuarios,
                "mensaje": "Error: El nombre de usuario y la contraseña no pueden estar vacíos.",
                "tipo_mensaje": "error"
            }
        )

    # Validar duplicados
    existente = db.query(Usuario).filter(Usuario.username == username.strip()).first()
    if existente:
        return templates.TemplateResponse(
            name="admin_usuarios.html",
            context={
                "request": request,
                "usuarios": usuarios,
                "mensaje": f"Error: El nombre de usuario '{username}' ya se encuentra registrado.",
                "tipo_mensaje": "error"
            }
        )

    try:
        nuevo_usuario = Usuario(
            username=username.strip(),
            password_hash=password_hash.strip(),
            rol=rol.strip() if rol else "Usuario",
            activo=activo
        )
        db.add(nuevo_usuario)
        db.commit()
        db.refresh(nuevo_usuario)
        
        usuarios = db.query(Usuario).all()
        return templates.TemplateResponse(
            name="admin_usuarios.html",
            context={
                "request": request,
                "usuarios": usuarios,
                "mensaje": f"¡Éxito! Usuario '{username}' creado correctamente.",
                "tipo_mensaje": "success"
            }
        )
    except Exception as e:
        db.rollback()
        return templates.TemplateResponse(
            name="admin_usuarios.html",
            context={
                "request": request,
                "usuarios": usuarios,
                "mensaje": f"Error al guardar en la base de datos: {str(e)}",
                "tipo_mensaje": "error"
            }
        )
