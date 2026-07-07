from datetime import datetime, date
from sqlalchemy import DateTime, func
from sqlalchemy.orm import declarative_base, declared_attr, Mapped, mapped_column

Base = declarative_base()


class TimestampMixin:
    """Agrega created_at/updated_at automáticos a cualquier modelo."""

    @declared_attr
    def created_at(cls) -> Mapped[datetime]:
        return mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    @declared_attr
    def updated_at(cls) -> Mapped[datetime]:
        return mapped_column(
            DateTime(timezone=True),
            server_default=func.now(),
            onupdate=func.now(),
            nullable=False,
        )