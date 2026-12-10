from app.core.database import SessionLocal
from app.models import (
    Company,
    User,
    Decision,
    DecisionEvidence,
    DecisionOutcome,
)

with SessionLocal() as session:

    company = session.query(Company).filter_by(
        name="EnterpriseIQ Demo Company"
    ).first()

    if not company:
        raise Exception("Company not found!")

    decision = Decision(
        company_id=company.id,
        title="Select Apex Office Supplies",
        decision_type="supplier_selection",
        description="Choose Apex for laptop procurement.",
        reason="Competitive pricing and delivery commitment.",
        expected_outcome="Delivery within 7 business days.",
        status="pending"
    )

    session.add(decision)
    session.flush()

    evidence = DecisionEvidence(
        decision_id=decision.id,
        evidence_type="supplier_quotation",
        description="10 laptops quoted at Rs. 58,000 each.",
        source="AOS-2026-1042"
    )

    session.add(evidence)

    outcome = DecisionOutcome(
        decision_id=decision.id,
        actual_outcome="Supplier delivered within 9 business days.",
        result_status="partially_successful",
        lessons_learned="Verify stock availability before finalizing orders."
    )

    session.add(outcome)
    session.commit()

    print("ODI records created successfully!")
    print("Decision ID:", decision.id)
    print("Evidence ID:", evidence.id)
    print("Outcome ID:", outcome.id)

    saved_decision = session.get(Decision, decision.id)

    saved_evidence = session.query(DecisionEvidence).filter_by(
        decision_id=decision.id
    ).all()

    saved_outcome = session.query(DecisionOutcome).filter_by(
        decision_id=decision.id
    ).first()

    print("\nDecision:", saved_decision.title)
    print("Expected:", saved_decision.expected_outcome)
    print("Evidence count:", len(saved_evidence))
    print("Actual:", saved_outcome.actual_outcome)
    print("Lesson:", saved_outcome.lessons_learned)
