from sqlalchemy import select

from app.core.database import SessionLocal
from app.models.company_memory import CompanyMemory

def save_company_memory(
    company_id: int,
    title: str,
    memory_type: str,
    content: str,
    source: str | None = None,
    metadata: dict | None = None
):
    """Save a memory for a company."""

    with SessionLocal() as session:
        memory = CompanyMemory(
            company_id=company_id,
            title=title,
            memory_type=memory_type,
            content=content,
            source=source,
            metadata_=metadata or {}
        )

        session.add(memory)
        session.commit()
        session.refresh(memory)

        return memory


def get_company_memories(
    company_id: int,
    memory_type: str | None = None,
    supplier: str | None = None
):
    """Retrieve company memories with optional filters."""

    with SessionLocal() as session:
        query = select(CompanyMemory).where(
            CompanyMemory.company_id == company_id
        )

        if memory_type:
            query = query.where(
                CompanyMemory.memory_type == memory_type
            )

        if supplier:
            query = query.where(
                CompanyMemory.metadata_["supplier"].astext == supplier
            )

        memories = session.scalars(query).all()

        return [
            {
                "id": memory.id,
                "title": memory.title,
                "memory_type": memory.memory_type,
                "content": memory.content,
                "source": memory.source,
                "metadata": memory.metadata_,
            }
            for memory in memories
        ]