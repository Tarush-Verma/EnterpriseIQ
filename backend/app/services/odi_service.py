
from app.core.database import SessionLocal
from app.models import Decision, DecisionEvidence, DecisionOutcome, User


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

def approve_decision(decision_id: int, approved_by: int):
    """Approve a pending business decision."""
    with SessionLocal() as session:
        try:
            decision = session.get(Decision, decision_id)

            if not decision:
                raise ValueError("Decision not found.")

            if decision.status != "pending":
                raise ValueError("Only pending decisions can be approved.")

            user = session.get(User, approved_by)

            if not user:
                raise ValueError("Approving user not found.")

            decision.approved_by = approved_by
            decision.status = "approved"

            session.commit()

            return {
                "decision_id": decision.id,
                "status": decision.status,
                "approved_by": decision.approved_by
            }

        except Exception:
            session.rollback()
            raise


def record_decision_outcome(
    decision_id: int,
    actual_outcome: str,
    result_status: str,
    lessons_learned: str | None = None
):
    """Record the actual outcome of an approved decision."""

    with SessionLocal() as session:
        try:
            decision = session.get(Decision, decision_id)

            if not decision:
                raise ValueError("Decision not found.")

            if decision.status != "approved":
                raise ValueError("Only approved decisions can have outcomes recorded.")

            existing_outcome = session.query(DecisionOutcome).filter_by(
                decision_id=decision_id
            ).first()

            if existing_outcome:
                raise ValueError("Outcome has already been recorded.")

            outcome = DecisionOutcome(
                decision_id=decision_id,
                actual_outcome=actual_outcome,
                result_status=result_status,
                lessons_learned=lessons_learned
            )

            session.add(outcome)
            decision.status = "completed"

            session.commit()

            return {
                "decision_id": decision.id,
                "status": decision.status,
                "actual_outcome": outcome.actual_outcome,
                "result_status": outcome.result_status,
                "lessons_learned": outcome.lessons_learned
            }

        except Exception:
            session.rollback()
            raise

def get_decision_history(decision_id: int):
    """Retrieve a decision with its evidence and actual outcome."""

    with SessionLocal() as session:
        decision = session.get(Decision, decision_id)

        if not decision:
            raise ValueError("Decision not found.")

        evidence_records = session.query(DecisionEvidence).filter_by(
            decision_id=decision_id
        ).all()

        outcome = session.query(DecisionOutcome).filter_by(
            decision_id=decision_id
        ).first()

        return {
            "decision": {
                "id": decision.id,
                "title": decision.title,
                "decision_type": decision.decision_type,
                "description": decision.description,
                "reason": decision.reason,
                "expected_outcome": decision.expected_outcome,
                "status": decision.status,
                "approved_by": decision.approved_by,
            },
            "evidence": [
                {
                    "evidence_type": item.evidence_type,
                    "description": item.description,
                    "source": item.source,
                }
                for item in evidence_records
            ],
            "outcome": {
                "actual_outcome": outcome.actual_outcome,
                "result_status": outcome.result_status,
                "lessons_learned": outcome.lessons_learned,
            } if outcome else None
        }


def get_company_decision_history(
    company_id: int,
    supplier: str | None = None,
    decision_type: str | None = None,
    limit: int = 10
):
    """Retrieve company decisions, evidence and outcomes."""

    with SessionLocal() as session:
        query = session.query(Decision).filter(
            Decision.company_id == company_id
        )

        if decision_type:
            query = query.filter(
                Decision.decision_type == decision_type
            )

        decisions = query.order_by(
            Decision.created_at.desc()
        ).limit(limit).all()

        results = []

        for decision in decisions:
            evidence_records = session.query(DecisionEvidence).filter_by(
                decision_id=decision.id
            ).all()

            outcome = session.query(DecisionOutcome).filter_by(
                decision_id=decision.id
            ).first()

            evidence = [
                {
                    "evidence_type": item.evidence_type,
                    "description": item.description,
                    "source": item.source
                }
                for item in evidence_records
            ]

            record = {
                "decision": {
                    "id": decision.id,
                    "title": decision.title,
                    "decision_type": decision.decision_type,
                    "description": decision.description,
                    "reason": decision.reason,
                    "expected_outcome": decision.expected_outcome,
                    "status": decision.status,
                    "approved_by": decision.approved_by
                },
                "evidence": evidence,
                "outcome": {
                    "actual_outcome": outcome.actual_outcome,
                    "result_status": outcome.result_status,
                    "lessons_learned": outcome.lessons_learned
                } if outcome else None
            }

            if supplier:
                searchable_text = " ".join([
                    decision.title or "",
                    decision.description or "",
                    decision.reason or "",
                    *[
                        f"{item['description']} {item['source'] or ''}"
                        for item in evidence
                    ],
                    outcome.actual_outcome if outcome else "",
                    outcome.lessons_learned or "" if outcome else ""
                ])

                if supplier.casefold() not in searchable_text.casefold():
                    continue

            results.append(record)

        return results