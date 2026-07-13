import uuid
from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.caja_inventario import VentaCaja, InventarioHarina
from app.schemas.caja_inventario import VentaCajaCreate, InventarioHarinaCreate


def get_ventas_caja(db: Session, fecha_inicio: date | None = None, fecha_fin: date | None = None) -> list[VentaCaja]:
    query = db.query(VentaCaja)
    if fecha_inicio:
        query = query.filter(VentaCaja.fecha >= fecha_inicio)
    if fecha_fin:
        query = query.filter(VentaCaja.fecha <= fecha_fin)
    return query.order_by(VentaCaja.fecha.desc()).all()


def create_venta_caja(db: Session, data: VentaCajaCreate, registrado_por: uuid.UUID) -> VentaCaja:
    db_venta = VentaCaja(**data.model_dump(), registrado_por=registrado_por)
    db.add(db_venta)
    db.commit()
    db.refresh(db_venta)
    return db_venta


def get_inventario(db: Session, fecha_inicio: date | None = None, fecha_fin: date | None = None) -> list[InventarioHarina]:
    query = db.query(InventarioHarina)
    if fecha_inicio:
        query = query.filter(InventarioHarina.fecha >= fecha_inicio)
    if fecha_fin:
        query = query.filter(InventarioHarina.fecha <= fecha_fin)
    return query.order_by(InventarioHarina.fecha.desc()).all()


def create_inventario(db: Session, data: InventarioHarinaCreate, registrado_por: uuid.UUID) -> InventarioHarina:
    db_inv = InventarioHarina(**data.model_dump(), registrado_por=registrado_por)
    db.add(db_inv)
    db.commit()
    db.refresh(db_inv)
    return db_inv


def get_saldo_sacos(db: Session) -> int:
    """Saldo acumulado: total entradas - total salidas, de siempre."""
    entradas = db.query(func.coalesce(func.sum(InventarioHarina.sacos_entrada), 0)).scalar()
    salidas = db.query(func.coalesce(func.sum(InventarioHarina.sacos_salida), 0)).scalar()
    return entradas - salidas