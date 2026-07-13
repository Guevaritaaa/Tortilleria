import uuid
from datetime import date

from pydantic import BaseModel, ConfigDict


class TortilleroBase(BaseModel):
    nombre_completo: str
    telefono: str | None = None
    pago_dia_completo: float = 200.00
    monto_feria: float = 200.00
    paquetes_asignados_manana: int = 25
    paquetes_asignados_tarde: int = 25
    precio_paquete: float = 20.00
    recibe_pago: bool = True  # False para el dueño


class TortilleroCreate(TortilleroBase):
    fecha_alta: date | None = None  # si no se manda, se usa hoy


class TortilleroUpdate(BaseModel):
    """Todo opcional, solo mandas lo que quieres cambiar."""
    nombre_completo: str | None = None
    telefono: str | None = None
    pago_dia_completo: float | None = None
    monto_feria: float | None = None
    paquetes_asignados_manana: int | None = None
    paquetes_asignados_tarde: int | None = None


class TortilleroOut(TortilleroBase):
    id: uuid.UUID
    fecha_alta: date
    fecha_baja: date | None
    activo: bool

    model_config = ConfigDict(from_attributes=True)