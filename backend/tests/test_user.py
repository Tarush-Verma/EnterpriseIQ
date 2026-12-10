from app.core.database import SessionLocal
from app.models.company import Company
from app.models.user import User

with SessionLocal() as session:
    company = session.query(Company).filter_by(
        name="EnterpriseIQ Demo Company"
    ).first()

    if not company:
        print("Company not found!")
    else:
        user = User(
            name="Demo Employee",
            email="employee@enterpriseiq.com",
            password_hash="dummy_hash_for_testing",
            role="employee",
            company_id=company.id
        )

        session.add(user)
        session.commit()
        session.refresh(user)

        print("User created successfully!")
        print("User ID:", user.id)
        print("User name:", user.name)

        print("Company:", user.company.name)
        print("Company users:", [u.name for u in company.users])