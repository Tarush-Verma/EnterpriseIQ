from datetime import datetime

from sqlalchemy import String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base

class DecisionOutcome(Base):
    __tablename__ = "decision_outcomes"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    decision_id: Mapped[int] = mapped_column(
        ForeignKey("decisions.id"),
        nullable=False,
        unique=True,
        index=True
    )

    actual_outcome: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    result_status: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    lessons_learned: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    evaluated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
