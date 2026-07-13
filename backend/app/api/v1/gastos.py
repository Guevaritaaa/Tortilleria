import uuid
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import require_admin
from app.crud import gasto as crud_gasto
from app.schemas.gasto import GastoCreate, GastoOut
from app.models.usuario import Usuario
from app.models.gasto import Gasto

router = APIRouter(prefix="/gastos", tags=["gastos"])


@router.get("/", response_model=list[GastoOut])
def listar_gastos(
    fecha_inicio: date | None = None,
    fecha_fin: date | None = None,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_gasto.get_gastos(db, fecha_inicio, fecha_fin)


@router.post("/", response_model=GastoOut, status_code=status.HTTP_201_CREATED)
def crear_gasto(
    data: GastoCreate,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_gasto.create_gasto(db, data, registrado_por=admin.id)


@router.delete("/{gasto_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_gasto(
    gasto_id: uuid.UUID,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    gasto = db.query(Gasto).filter(Gasto.id == gasto_id).first()
    if not gasto:
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    crud_gasto.delete_gasto(db, gasto)