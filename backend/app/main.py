from fastapi import FastAPI

from app.api.v1 import auth, gastos, usuarios, tortilleros, ventas, caja_inventario, dashboard

app = FastAPI(title="Tortillería API")

app.include_router(auth.router, prefix="/api/v1")
app.include_router(usuarios.router, prefix="/api/v1")
app.include_router(tortilleros.router, prefix="/api/v1")
app.include_router(ventas.router, prefix="/api/v1")
app.include_router(gastos.router, prefix="/api/v1")
app.include_router(caja_inventario.router, prefix="/api/v1")
app.include_router(dashboard.router, prefix="/api/v1")




@app.get("/")
def root():
    return {"status": "ok"}