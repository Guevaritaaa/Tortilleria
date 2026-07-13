from datetime import date
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import require_admin
from app.crud import dashboard as crud_dashboard
from app.schemas.dashboard import ResumenFinanciero, FaltantePorTortillero
from app.models.usuario import Usuario

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/resumen", response_model=ResumenFinanciero)
def resumen_financiero(
    fecha_inicio: date,
    fecha_fin: date,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_dashboard.get_resumen_financiero(db, fecha_inicio, fecha_fin)


@router.get("/faltantes", response_model=list[FaltantePorTortillero])
def faltantes_por_tortillero(
    fecha_inicio: date,
    fecha_fin: date,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin),
):
    return crud_dashboard.get_faltantes_por_tortillero(db, fecha_inicio, fecha_fin)