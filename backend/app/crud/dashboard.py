from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.venta import VentaTortillero
from app.models.gasto import Gasto, CategoriaGasto
from app.models.caja_inventario import VentaCaja
from app.models.tortillero import Tortillero


def get_resumen_financiero(db: Session, fecha_inicio: date, fecha_fin: date) -> dict:
    total_ventas_tortilleros = db.query(
        func.coalesce(func.sum(VentaTortillero.monto_entregado), 0)
    ).filter(VentaTortillero.fecha.between(fecha_inicio, fecha_fin)).scalar()

    total_ventas_caja = db.query(
        func.coalesce(func.sum(VentaCaja.monto_total), 0)
    ).filter(VentaCaja.fecha.between(fecha_inicio, fecha_fin)).scalar()

    total_gastos_negocio = db.query(
        func.coalesce(func.sum(Gasto.monto), 0)
    ).filter(
        Gasto.fecha.between(fecha_inicio, fecha_fin),
        Gasto.categoria != CategoriaGasto.SUELDO_ADMIN,
    ).scalar()

    total_sueldos_admin = db.query(
        func.coalesce(func.sum(Gasto.monto), 0)
    ).filter(
        Gasto.fecha.between(fecha_inicio, fecha_fin),
        Gasto.categoria == CategoriaGasto.SUELDO_ADMIN,
    ).scalar()

    total_pagado_tortilleros = db.query(
        func.coalesce(func.sum(VentaTortillero.pago_dia), 0)
    ).filter(VentaTortillero.fecha.between(fecha_inicio, fecha_fin)).scalar()

    total_faltantes = db.query(
        func.coalesce(func.sum(VentaTortillero.faltante), 0)
    ).filter(VentaTortillero.fecha.between(fecha_inicio, fecha_fin)).scalar()

    ingresos_totales = float(total_ventas_tortilleros) + float(total_ventas_caja)
    ganancia_neta = (
        ingresos_totales
        - float(total_gastos_negocio)
        - float(total_sueldos_admin)
        - float(total_pagado_tortilleros)
    )

    return {
        "fecha_inicio": fecha_inicio,
        "fecha_fin": fecha_fin,
        "total_ventas_tortilleros": float(total_ventas_tortilleros),
        "total_ventas_caja": float(total_ventas_caja),
        "ingresos_totales": ingresos_totales,
        "total_gastos_negocio": float(total_gastos_negocio),
        "total_sueldos_admin": float(total_sueldos_admin),
        "total_pagado_tortilleros": float(total_pagado_tortilleros),
        "total_faltantes": float(total_faltantes),
        "ganancia_neta": ganancia_neta,
    }


def get_faltantes_por_tortillero(db: Session, fecha_inicio: date, fecha_fin: date) -> list[dict]:
    resultados = (
        db.query(
            Tortillero.id,
            Tortillero.nombre_completo,
            func.coalesce(func.sum(VentaTortillero.faltante), 0).label("total_faltante"),
            func.count(VentaTortillero.id).filter(VentaTortillero.faltante > 0).label("dias_con_faltante"),
        )
        .join(VentaTortillero, VentaTortillero.tortillero_id == Tortillero.id)
        .filter(VentaTortillero.fecha.between(fecha_inicio, fecha_fin))
        .group_by(Tortillero.id, Tortillero.nombre_completo)
        .having(func.sum(VentaTortillero.faltante) > 0)
        .order_by(func.sum(VentaTortillero.faltante).desc())
        .all()
    )
    return [
        {
            "tortillero_id": str(r.id),
            "nombre_completo": r.nombre_completo,
            "total_faltante": float(r.total_faltante),
            "dias_con_faltante": r.dias_con_faltante,
        }
        for r in resultados
    ]