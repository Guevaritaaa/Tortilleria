from app.core.database import SessionLocal
from app.core.config import settings
from app.models.usuario import Usuario, RolUsuario
from app.core.security import hash_password

db = SessionLocal()

existe = db.query(Usuario).filter(Usuario.email == settings.admin_email).first()

if existe:
    print("Ya existe ese admin, no se creó nada.")
else:
    admin = Usuario(
        nombre_completo=settings.admin_nombre,
        email=settings.admin_email,
        password_hash=hash_password(settings.admin_password),
        rol=RolUsuario.ADMIN,
        activo=True,
    )
    db.add(admin)
    db.commit()
    print("Admin creado:", admin.email)

db.close()