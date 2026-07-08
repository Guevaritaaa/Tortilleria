from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator
from sqlalchemy.orm import Session
from app.core.config import settings
from app.models.base import Base  # la misma Base que usan todos tus modelos

engine = create_engine(settings.database_url, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Dependency de FastAPI: abre sesión, la cierra siempre al terminar el request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()