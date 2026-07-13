import uuid
from datetime import date

from pydantic import BaseModel, ConfigDict, Field

from app.models.gasto import CategoriaGasto


class GastoCreate(BaseModel):
    fecha: date
    categoria: CategoriaGasto
    descripcion: str
    monto: float = Field(ge=0)
    beneficiario_id: uuid.UUID | None = None  # solo para sueldo_admin


class GastoOut(GastoCreate):
    id: uuid.UUID
    registrado_por: uuid.UUID
    model_config = ConfigDict(from_attributes=True)