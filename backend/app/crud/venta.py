import uuid
from sqlalchemy.orm import Session

from app.models.venta import VentaTortillero, GastoTortillero, Turno
from app.models.tortillero import Tortillero
from app.schemas.venta import VentaTortilleroCreate


def get_venta(db: Session, venta_id: uuid.UUID) -> VentaTortillero | None:
    return db.query(VentaTortillero).filter(VentaTortillero.id == venta_id).first()


def get_ventas_por_tortillero(db: Session, tortillero_id: uuid.UUID) -> list[VentaTortillero]:
    return (
        db.query(VentaTortillero)
        .filter(VentaTortillero.tortillero_id == tortillero_id)
        .order_by(VentaTortillero.fecha.desc())
        .all()
    )


def get_ventas_por_fecha(db: Session, fecha) -> list[VentaTortillero]:
    return db.query(VentaTortillero).filter(VentaTortillero.fecha == fecha).all()


def create_venta(
    db: Session, tortillero: Tortillero, data: VentaTortilleroCreate, registrado_por: uuid.UUID
) -> VentaTortillero:
    # snapshot de paquetes asignados según el turno, tal como estaban ese día
    paquetes_asignados = (
        tortillero.paquetes_asignados_manana
        if data.turno == Turno.MANANA
        else tortillero.paquetes_asignados_tarde
    )

    total_gastos_personales = sum(g.monto for g in data.gastos_personales)

    faltante = data.monto_esperado - data.monto_entregado - total_gastos_personales
    faltante = max(faltante, 0)  # nunca negativo, si sobra no es "faltante"

    # regla del negocio: si no falta nada, se paga el día completo (solo si el tortillero cobra)
    pago_dia = tortillero.pago_dia_completo if (faltante == 0 and tortillero.recibe_pago) else 0

    db_venta = VentaTortillero(
        tortillero_id=tortillero.id,
        fecha=data.fecha,
        turno=data.turno,
        paquetes_asignados=paquetes_asignados,
        paquetes_vendidos=data.paquetes_vendidos,
        monto_esperado=data.monto_esperado,
        monto_entregado=data.monto_entregado,
        feria_entregada=data.feria_entregada,
        feria_completa=data.feria_completa,
        faltante=faltante,
        pago_dia=pago_dia,
        registrado_por=registrado_por,
    )
    db.add(db_venta)
    db.flush()  # para tener db_venta.id antes del commit

    for gasto in data.gastos_personales:
        db.add(
            GastoTortillero(
                venta_id=db_venta.id,
                motivo=gasto.motivo,
                monto=gasto.monto,
                registrado_por=registrado_por,
            )
        )

    db.commit()
    db.refresh(db_venta)
    return db_venta