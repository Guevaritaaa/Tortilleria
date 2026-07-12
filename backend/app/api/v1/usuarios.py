from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import require_admin
from app.crud.usuario import create_usuario, get_usuario_by_email
from app.schemas.usuario import UsuarioCreate, UsuarioOut
from app.models.usuario import Usuario

router = APIRouter(prefix="/usuarios", tags=["usuarios"])


@router.post("/", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
def crear_usuario(
    usuario_in: UsuarioCreate,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),  # solo un admin puede crear usuarios
):
    if get_usuario_by_email(db, usuario_in.email):
        raise HTTPException(status_code=400, detail="Ese correo ya está registrado")
    return create_usuario(db, usuario_in)