import uuid
from datetime import date

from pydantic import BaseModel, ConfigDict

from app.models.venta import Turno


class GastoTortilleroCreate(BaseModel):
    motivo: str
    monto: float


class GastoTortilleroOut(GastoTortilleroCreate):
    id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)


class VentaTortilleroCreate(BaseModel):
    tortillero_id: uuid.UUID
    fecha: date
    turno: Turno
    paquetes_vendidos: int
    monto_esperado: float   # lo que debía traer (tú lo calculas: precio x paquetes)
    monto_entregado: float  # lo que realmente entregó
    feria_entregada: float
    feria_completa: bool = True
    gastos_personales: list[GastoTortilleroCreate] = []  # se compró algo, se ponchó, etc.


class VentaTortilleroOut(BaseModel):
    id: uuid.UUID
    tortillero_id: uuid.UUID
    fecha: date
    turno: Turno
    paquetes_asignados: int
    paquetes_vendidos: int
    monto_esperado: float
    monto_entregado: float
    feria_entregada: float
    feria_completa: bool
    faltante: float
    pago_dia: float
    gastos_personales: list[GastoTortilleroOut] = []

    model_config = ConfigDict(from_attributes=True)