import uuid
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import decode_access_token
from app.crud.usuario import get_usuario_by_id
from app.models.usuario import Usuario, RolUsuario

from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security_scheme = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    db: Session = Depends(get_db),
) -> Usuario:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudo validar la sesión",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_access_token(credentials.credentials)
        usuario_id_raw = payload.get("usuario_id")
        if usuario_id_raw is None:
            raise credentials_exception
        usuario_id = uuid.UUID(usuario_id_raw)  # <- ahora dentro del try
    except (JWTError, ValueError):
        raise credentials_exception

    usuario = get_usuario_by_id(db, usuario_id)
    if usuario is None or not usuario.activo:
        raise credentials_exception
    return usuario


def require_admin(usuario: Usuario = Depends(get_current_user)) -> Usuario:
    if usuario.rol != RolUsuario.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Solo un admin puede hacer esto",
        )
    return usuario