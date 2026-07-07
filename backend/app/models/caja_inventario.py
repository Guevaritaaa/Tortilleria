import uuid
from datetime import date

from sqlalchemy import ForeignKey, Numeric, Date, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin


class VentaCaja(Base, TimestampMixin):
    """Venta directa en el local, no pasa por un tortillero."""
    __tablename__ = "ventas_caja"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    fecha: Mapped[date] = mapped_column(Date, nullable=False)
    monto_total: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    registrado_por: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("usuarios.id")
    )


class InventarioHarina(Base, TimestampMixin):
    """Movimiento diario de sacos de harina (entradas/salidas)."""
    __tablename__ = "inventario_harina"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    fecha: Mapped[date] = mapped_column(Date, nullable=False)
    sacos_entrada: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    sacos_salida: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    # sacos_disponibles se calcula en el backend (saldo acumulado), no se
    # guarda como fuente de verdad para evitar inconsistencias.
    registrado_por: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("usuarios.id")
    )
