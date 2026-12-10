
from app.core.database import SessionLocal
from app.models.company import Company

with SessionLocal() as session:
    company = session.query(Company).filter_by(
        name="EnterpriseIQ Demo Company"
    ).first()

    if company:
        company.industry = "AI and Technology"
        session.commit()
        session.refresh(company)

        print("Company updated successfully!")
        print("Updated industry:", company.industry)
    else:
        print("Company not found!")
