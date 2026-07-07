import uuid
from datetime import date

from sqlalchemy import ForeignKey, Numeric, Integer, Date, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Tortillero(Base, TimestampMixin):
    __tablename__ = "tortilleros"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    usuario_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("usuarios.id", ondelete="CASCADE"), unique=True
    )

    # False para el dueño: vende y se registra igual (faltantes, kilos, etc.)
    # pero no cobra pago_dia_completo, es su propio negocio.
    recibe_pago: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    # Configuración editable por admin, no hardcodeada
    pago_dia_completo: Mapped[float] = mapped_column(Numeric(10, 2), default=200.00, nullable=False)
    monto_feria: Mapped[float] = mapped_column(Numeric(10, 2), default=200.00, nullable=False)

    paquetes_asignados_manana: Mapped[int] = mapped_column(Integer, default=25, nullable=False)
    paquetes_asignados_tarde: Mapped[int] = mapped_column(Integer, default=25, nullable=False)

    fecha_alta: Mapped[date] = mapped_column(Date, nullable=False)
    fecha_baja: Mapped[date | None] = mapped_column(Date, nullable=True)

    usuario: Mapped["Usuario"] = relationship(back_populates="tortillero")
    ventas: Mapped[list["VentaTortillero"]] = relationship(
        back_populates="tortillero", cascade="all, delete-orphan"
    )

    @property
    def activo(self) -> bool:
        """Dar de baja = poner fecha_baja, nunca borrar el registro (se pierde historial)."""
        return self.fecha_baja is None

    def __repr__(self) -> str:
        return f"<Tortillero {self.id} activo={self.activo}>"
