import uuid
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.database import get_db
from app.api.deps import require_admin
from app.crud import venta as crud_venta, tortillero as crud_tortillero
from app.schemas.venta import VentaTortilleroCreate, VentaTortilleroOut
from app.models.usuario import Usuario

router = APIRouter(prefix="/ventas", tags=["ventas"])


@router.post("/", response_model=VentaTortilleroOut, status_code=status.HTTP_201_CREATED)
def registrar_venta(
    data: VentaTortilleroCreate,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    tortillero = crud_tortillero.get_tortillero(db, data.tortillero_id)
    if not tortillero:
        raise HTTPException(status_code=404, detail="Tortillero no encontrado")
    if not tortillero.activo:
        raise HTTPException(status_code=400, detail="Ese tortillero está dado de baja")

    try:
        return crud_venta.create_venta(db, tortillero, data, registrado_por=admin.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Ya existe un corte para ese tortillero, fecha y turno")


@router.get("/tortillero/{tortillero_id}", response_model=list[VentaTortilleroOut])
def historial_por_tortillero(
    tortillero_id: uuid.UUID,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_venta.get_ventas_por_tortillero(db, tortillero_id)


@router.get("/fecha/{fecha}", response_model=list[VentaTortilleroOut])
def ventas_del_dia(
    fecha: date,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_venta.get_ventas_por_fecha(db, fecha)