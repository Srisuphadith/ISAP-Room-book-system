from datetime import datetime

from sqlalchemy import (
    String,
    Boolean,
    DateTime
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column
)

from ..database import Base


class AdminRegistrationToken(Base):
    __tablename__ = "admin_registration_tokens"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    staff_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False
    )

    is_used: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    updated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True)
    )

    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True)
    )