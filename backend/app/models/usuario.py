import uuid
import enum

from sqlalchemy import String, Boolean, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class RolUsuario(str, enum.Enum):
    ADMIN = "admin"
    TORTILLERO = "tortillero"
    CLIENTE = "cliente"


class Usuario(Base, TimestampMixin):
    __tablename__ = "usuarios"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    nombre_completo: Mapped[str] = mapped_column(String(150), nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    rol: Mapped[RolUsuario] = mapped_column(
        SAEnum(RolUsuario, name="rol_usuario"), nullable=False
    )
    activo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    # Un usuario con rol TORTILLERO tiene un perfil extendido 1-a-1
    tortillero: Mapped["Tortillero"] = relationship(
        back_populates="usuario", uselist=False, cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Usuario {self.email} ({self.rol})>"
