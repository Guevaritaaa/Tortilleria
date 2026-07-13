import uuid
from datetime import date
from typing import TYPE_CHECKING


from sqlalchemy import ForeignKey, Numeric, Integer, Date, Boolean, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin
if TYPE_CHECKING:
    from app.models.venta import VentaTortillero

class Tortillero(Base, TimestampMixin):
    __tablename__ = "tortilleros"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )

    # Ya NO depende de usuarios — el tortillero no tiene cuenta/login.
    nombre_completo: Mapped[str] = mapped_column(String(150), nullable=False)
    telefono: Mapped[str | None] = mapped_column(String(20), nullable=True)

    recibe_pago: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    pago_dia_completo: Mapped[float] = mapped_column(Numeric(10, 2), default=200.00, nullable=False)
    monto_feria: Mapped[float] = mapped_column(Numeric(10, 2), default=200.00, nullable=False)
    paquetes_asignados_manana: Mapped[int] = mapped_column(Integer, default=25, nullable=False)
    paquetes_asignados_tarde: Mapped[int] = mapped_column(Integer, default=25, nullable=False)
    precio_paquete: Mapped[float] = mapped_column(Numeric(10, 2), default=20.00, nullable=False)

    fecha_alta: Mapped[date] = mapped_column(Date, nullable=False)
    fecha_baja: Mapped[date | None] = mapped_column(Date, nullable=True)

    ventas: Mapped[list["VentaTortillero"]] = relationship(
        back_populates="tortillero", cascade="all, delete-orphan"
    )

    @property
    def activo(self) -> bool:
        return self.fecha_baja is None

    def __repr__(self) -> str:
        return f"<Tortillero {self.nombre_completo} activo={self.activo}>"