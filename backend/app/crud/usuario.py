import uuid
from sqlalchemy.orm import Session

from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate
from app.core.security import hash_password


def get_usuario_by_email(db: Session, email: str) -> Usuario | None:
    return db.query(Usuario).filter(Usuario.email == email).first()


def get_usuario_by_id(db: Session, usuario_id: uuid.UUID) -> Usuario | None:
    return db.query(Usuario).filter(Usuario.id == usuario_id).first()


def create_usuario(db: Session, usuario_in: UsuarioCreate) -> Usuario:
    db_usuario = Usuario(
        nombre_completo=usuario_in.nombre_completo,
        email=usuario_in.email,
        password_hash=hash_password(usuario_in.password),
        rol=usuario_in.rol,
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario