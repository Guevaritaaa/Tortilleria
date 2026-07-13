import uuid
import enum
from datetime import date

from sqlalchemy import ForeignKey, Numeric, Integer, Date, Boolean, Enum as SAEnum, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import UniqueConstraint
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.tortillero import Tortillero

from app.models.base import Base, TimestampMixin


class Turno(str, enum.Enum):
    MANANA = "manana"
    TARDE = "tarde"


class VentaTortillero(Base, TimestampMixin):
    """
    Corte de un turno de un tortillero. La feria ($200 en monedas) NUNCA
    entra en monto_esperado/monto_entregado — es cambio que se recupera
    aparte, no es venta.
    """
    __tablename__ = "ventas_tortillero"
    __table_args__ = (
        UniqueConstraint("tortillero_id", "fecha", "turno", name="uq_venta_tortillero_fecha_turno"),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    tortillero_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tortilleros.id", ondelete="CASCADE")
    )
    fecha: Mapped[date] = mapped_column(Date, nullable=False)
    turno: Mapped[Turno] = mapped_column(SAEnum(Turno, name="turno_venta"), nullable=False)

    # Snapshot: si el admin cambia paquetes_asignados después, este corte no se altera
    paquetes_asignados: Mapped[int] = mapped_column(Integer, nullable=False)
    paquetes_vendidos: Mapped[int] = mapped_column(Integer, nullable=False)

    monto_esperado: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    monto_entregado: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)

    # Feria: se entrega y se debe devolver completa, aparte de la venta
    feria_entregada: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    feria_completa: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    # faltante = monto_esperado - monto_entregado - suma(gastos_tortillero del día)
    # se recalcula en el backend al guardar, no se confía en el cliente
    faltante: Mapped[float] = mapped_column(Numeric(10, 2), default=0, nullable=False)
    pago_dia: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)

    registrado_por: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("usuarios.id")
    )

    tortillero: Mapped["Tortillero"] = relationship(back_populates="ventas")
    gastos_personales: Mapped[list["GastoTortillero"]] = relationship(
        back_populates="venta", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<VentaTortillero {self.fecha} {self.turno} tortillero={self.tortillero_id}>"


class GastoTortillero(Base, TimestampMixin):
    """
    Gasto PERSONAL del tortillero durante su turno (se compró algo, se ponchó
    una llanta, etc). Se descuenta de su pago del día. NO es lo mismo que la
    tabla `gastos` del negocio, y la gasolina de los botes NUNCA va aquí
    (no se descuenta a nadie).
    """
    __tablename__ = "gastos_tortillero"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    venta_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("ventas_tortillero.id", ondelete="CASCADE")
    )
    motivo: Mapped[str] = mapped_column(Text, nullable=False)
    monto: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)

    registrado_por: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("usuarios.id")
    )

    venta: Mapped["VentaTortillero"] = relationship(back_populates="gastos_personales")

    def __repr__(self) -> str:
        return f"<GastoTortillero {self.motivo} ${self.monto}>"
