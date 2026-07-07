import uuid
import enum
from datetime import date

from sqlalchemy import ForeignKey, Numeric, Date, Enum as SAEnum, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin


class CategoriaGasto(str, enum.Enum):
    HARINA = "harina"
    MANTENIMIENTO = "mantenimiento"
    SUELDO_ADMIN = "sueldo_admin"
    OTRO = "otro"
    # Nota: gasolina NO va aquí, se guarda en botes y no se descuenta a nadie.


class Gasto(Base, TimestampMixin):
    """Gastos del negocio en general, no ligados a un tortillero específico."""
    __tablename__ = "gastos"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    fecha: Mapped[date] = mapped_column(Date, nullable=False)
    categoria: Mapped[CategoriaGasto] = mapped_column(
        SAEnum(CategoriaGasto, name="categoria_gasto"), nullable=False
    )
    descripcion: Mapped[str] = mapped_column(Text, nullable=False)
    monto: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)

    # Quién recibe el gasto (ej. sueldo_admin -> tú o tu hermano). NULL para
    # gastos que no son de una persona (harina, mantenimiento).
    beneficiario_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("usuarios.id"), nullable=True
    )
    registrado_por: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("usuarios.id")
    )

    def __repr__(self) -> str:
        return f"<Gasto {self.categoria} ${self.monto}>"
