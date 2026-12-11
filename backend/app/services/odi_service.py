
from app.core.database import SessionLocal
from app.models import Decision, DecisionEvidence


def create_decision(
    company_id: int,
    title: str,
    decision_type: str,
    description: str,
    reason: str,
    expected_outcome: str,
    evidence: list[dict] | None = None
):
    """Create a business decision with its supporting evidence."""

    with SessionLocal() as session:
        try:
            decision = Decision(
                company_id=company_id,
                title=title,
                decision_type=decision_type,
                description=description,
                reason=reason,
                expected_outcome=expected_outcome,
                status="pending"
            )

            session.add(decision)
            session.flush()

            for item in evidence or []:
                record = DecisionEvidence(
                    decision_id=decision.id,
                    evidence_type=item["evidence_type"],
                    description=item["description"],
                    source=item.get("source")
                )

                session.add(record)

            session.commit()

            return {
                "decision_id": decision.id,
                "title": decision.title,
                "status": decision.status
            }

        except Exception:
            session.rollback()
            raise
