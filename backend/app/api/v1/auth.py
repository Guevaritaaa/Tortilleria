from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import verify_password, create_access_token
from app.crud.usuario import get_usuario_by_email
from app.models.usuario import Usuario
from app.schemas.auth import LoginRequest, Token
from app.api.deps import get_current_user
from app.schemas.usuario import UsuarioOut

router = APIRouter(prefix="/auth", tags=["auth"])

@router.get("/me", response_model=UsuarioOut)
def me(usuario: Usuario = Depends(get_current_user)):
    return usuario

@router.post("/login", response_model=Token)
def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    usuario = get_usuario_by_email(db, credentials.email)

    if not usuario or not verify_password(credentials.password, usuario.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos",
        )

    if not usuario.activo:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuario dado de baja",
        )

    access_token = create_access_token(data={"usuario_id": str(usuario.id)})
    return Token(access_token=access_token)