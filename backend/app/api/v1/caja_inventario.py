from datetime import date
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import require_admin
from app.crud import caja_inventario as crud_ci
from app.schemas.caja_inventario import (
    VentaCajaCreate, VentaCajaOut, InventarioHarinaCreate, InventarioHarinaOut
)
from app.models.usuario import Usuario

router = APIRouter(prefix="/caja-inventario", tags=["caja e inventario"])


@router.get("/ventas-caja", response_model=list[VentaCajaOut])
def listar_ventas_caja(
    fecha_inicio: date | None = None,
    fecha_fin: date | None = None,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_ci.get_ventas_caja(db, fecha_inicio, fecha_fin)


@router.post("/ventas-caja", response_model=VentaCajaOut, status_code=status.HTTP_201_CREATED)
def crear_venta_caja(
    data: VentaCajaCreate,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_ci.create_venta_caja(db, data, registrado_por=admin.id)


@router.get("/inventario-harina", response_model=list[InventarioHarinaOut])
def listar_inventario(
    fecha_inicio: date | None = None,
    fecha_fin: date | None = None,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_ci.get_inventario(db, fecha_inicio, fecha_fin)


@router.post("/inventario-harina", response_model=InventarioHarinaOut, status_code=status.HTTP_201_CREATED)
def crear_inventario(
    data: InventarioHarinaCreate,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_ci.create_inventario(db, data, registrado_por=admin.id)


@router.get("/inventario-harina/saldo")
def saldo_actual(
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return {"sacos_disponibles": crud_ci.get_saldo_sacos(db)}