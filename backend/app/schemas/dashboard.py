from datetime import date
from pydantic import BaseModel


class ResumenFinanciero(BaseModel):
    fecha_inicio: date
    fecha_fin: date

    total_ventas_tortilleros: float   # suma de monto_entregado
    total_ventas_caja: float
    ingresos_totales: float           # ventas_tortilleros + ventas_caja

    total_gastos_negocio: float       # gastos que NO son sueldo_admin
    total_sueldos_admin: float        # gastos categoria sueldo_admin
    total_pagado_tortilleros: float   # suma de pago_dia

    total_faltantes: float            # suma de faltante (dinero que no se recuperó)

    ganancia_neta: float              # ingresos - gastos_negocio - sueldos - pagos_tortilleros


class FaltantePorTortillero(BaseModel):
    tortillero_id: str
    nombre_completo: str
    total_faltante: float
    dias_con_faltante: int