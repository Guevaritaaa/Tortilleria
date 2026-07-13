from fastapi import FastAPI

from app.api.v1 import auth, usuarios, tortilleros, ventas

app = FastAPI(title="Tortillería API")

app.include_router(auth.router, prefix="/api/v1")
app.include_router(usuarios.router, prefix="/api/v1")
app.include_router(tortilleros.router, prefix="/api/v1")
app.include_router(ventas.router, prefix="/api/v1")


@app.get("/")
def root():
    return {"status": "ok"}