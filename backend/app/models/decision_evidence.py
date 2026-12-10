from datetime import datetime

from sqlalchemy import String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base

class DecisionEvidence(Base):
    __tablename__ = "decision_evidence"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    decision_id: Mapped[int] = mapped_column(
        ForeignKey("decisions.id"),
        nullable=False,
        index=True
    )

    evidence_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    source: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )