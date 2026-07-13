import uuid
from datetime import date
from sqlalchemy.orm import Session

from app.models.tortillero import Tortillero
from app.schemas.tortillero import TortilleroCreate, TortilleroUpdate


def get_tortillero(db: Session, tortillero_id: uuid.UUID) -> Tortillero | None:
    return db.query(Tortillero).filter(Tortillero.id == tortillero_id).first()


def get_tortilleros(db: Session, solo_activos: bool = False) -> list[Tortillero]:
    query = db.query(Tortillero)
    if solo_activos:
        query = query.filter(Tortillero.fecha_baja.is_(None))
    return query.order_by(Tortillero.nombre_completo).all()


def create_tortillero(db: Session, data: TortilleroCreate) -> Tortillero:
    db_tortillero = Tortillero(
        **data.model_dump(exclude={"fecha_alta"}),
        fecha_alta=data.fecha_alta or date.today(),
    )
    db.add(db_tortillero)
    db.commit()
    db.refresh(db_tortillero)
    return db_tortillero


def update_tortillero(db: Session, tortillero: Tortillero, data: TortilleroUpdate) -> Tortillero:
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(tortillero, campo, valor)
    db.commit()
    db.refresh(tortillero)
    return tortillero


def dar_de_baja(db: Session, tortillero: Tortillero) -> Tortillero:
    tortillero.fecha_baja = date.today()
    db.commit()
    db.refresh(tortillero)
    return tortillero


def dar_de_alta(db: Session, tortillero: Tortillero) -> Tortillero:
    """Reactivar un tortillero que se había dado de baja."""
    tortillero.fecha_baja = None
    db.commit()
    db.refresh(tortillero)
    return tortillero