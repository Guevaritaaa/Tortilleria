import uuid
from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class VentaCajaCreate(BaseModel):
    fecha: date
    monto_total: float = Field(ge=0)


class VentaCajaOut(VentaCajaCreate):
    id: uuid.UUID
    registrado_por: uuid.UUID
    model_config = ConfigDict(from_attributes=True)


class InventarioHarinaCreate(BaseModel):
    fecha: date
    sacos_entrada: int = Field(ge=0, default=0)
    sacos_salida: int = Field(ge=0, default=0)


class InventarioHarinaOut(InventarioHarinaCreate):
    id: uuid.UUID
    registrado_por: uuid.UUID
    model_config = ConfigDict(from_attributes=True)