import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import require_admin
from app.crud import tortillero as crud_tortillero
from app.schemas.tortillero import TortilleroCreate, TortilleroUpdate, TortilleroOut
from app.models.usuario import Usuario

router = APIRouter(prefix="/tortilleros", tags=["tortilleros"])


@router.get("/", response_model=list[TortilleroOut])
def listar_tortilleros(
    solo_activos: bool = False,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_tortillero.get_tortilleros(db, solo_activos)


@router.post("/", response_model=TortilleroOut, status_code=status.HTTP_201_CREATED)
def crear_tortillero(
    data: TortilleroCreate,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_tortillero.create_tortillero(db, data)


@router.patch("/{tortillero_id}", response_model=TortilleroOut)
def editar_tortillero(
    tortillero_id: uuid.UUID,
    data: TortilleroUpdate,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    tortillero = crud_tortillero.get_tortillero(db, tortillero_id)
    if not tortillero:
        raise HTTPException(status_code=404, detail="Tortillero no encontrado")
    return crud_tortillero.update_tortillero(db, tortillero, data)


@router.post("/{tortillero_id}/baja", response_model=TortilleroOut)
def baja_tortillero(
    tortillero_id: uuid.UUID,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    tortillero = crud_tortillero.get_tortillero(db, tortillero_id)
    if not tortillero:
        raise HTTPException(status_code=404, detail="Tortillero no encontrado")
    return crud_tortillero.dar_de_baja(db, tortillero)


@router.post("/{tortillero_id}/alta", response_model=TortilleroOut)
def reactivar_tortillero(
    tortillero_id: uuid.UUID,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    tortillero = crud_tortillero.get_tortillero(db, tortillero_id)
    if not tortillero:
        raise HTTPException(status_code=404, detail="Tortillero no encontrado")
    return crud_tortillero.dar_de_alta(db, tortillero)