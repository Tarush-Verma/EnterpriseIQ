from app.core.database import SessionLocal

from app.models.company import Company
from app.models.user import User
from app.models.company_memory import CompanyMemory

with SessionLocal() as session:

    company = session.query(Company).filter_by(
        name="EnterpriseIQ Demo Company"
    ).first()

    if not company:
        print("Company not found!")
    else:
        memory = CompanyMemory(
            company_id=company.id,
            title="Apex Supplier Delivery History",
            memory_type="supplier_history",
            content=(
                "Apex Office Supplies previously quoted "
                "a delivery timeline of 7 business days. "
                "Stock availability should be verified."
            ),
            source="Supplier quotation AOS-2026-1042",
            metadata_={
                "supplier": "Apex Office Supplies",
                "category": "delivery",
                "status": "pending_verification"
            }
        )

        session.add(memory)
        session.commit()
        session.refresh(memory)

        print("Company memory saved!")
        print("Memory ID:", memory.id)

        saved_memory = session.query(CompanyMemory).filter_by(
            id=memory.id
        ).first()

        print("\nMemory retrieved!")
        print("Title:", saved_memory.title)
        print("Content:", saved_memory.content)
        print("Metadata:", saved_memory.metadata_)

        print("\nCompany:", saved_memory.company.name)
        print(
            "Total memories:",
            len(saved_memory.company.memories)
        )
