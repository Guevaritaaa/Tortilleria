import uuid
from datetime import datetime

from pydantic import BaseModel, EmailStr, ConfigDict

from app.models.usuario import RolUsuario


class UsuarioBase(BaseModel):
    nombre_completo: str
    email: EmailStr
    rol: RolUsuario


class UsuarioCreate(UsuarioBase):
    password: str  # texto plano, solo en el request; se hashea antes de guardar


class UsuarioOut(UsuarioBase):
    id: uuid.UUID
    activo: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)  # permite leer desde el modelo SQLAlchemy