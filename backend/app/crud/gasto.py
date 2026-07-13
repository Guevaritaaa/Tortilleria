import uuid
from datetime import date
from sqlalchemy.orm import Session

from app.models.gasto import Gasto
from app.schemas.gasto import GastoCreate


def get_gastos(
    db: Session, fecha_inicio: date | None = None, fecha_fin: date | None = None
) -> list[Gasto]:
    query = db.query(Gasto)
    if fecha_inicio:
        query = query.filter(Gasto.fecha >= fecha_inicio)
    if fecha_fin:
        query = query.filter(Gasto.fecha <= fecha_fin)
    return query.order_by(Gasto.fecha.desc()).all()


def create_gasto(db: Session, data: GastoCreate, registrado_por: uuid.UUID) -> Gasto:
    db_gasto = Gasto(**data.model_dump(), registrado_por=registrado_por)
    db.add(db_gasto)
    db.commit()
    db.refresh(db_gasto)
    return db_gasto


def delete_gasto(db: Session, gasto: Gasto) -> None:
    db.delete(gasto)
    db.commit()