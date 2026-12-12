from app.knowledge_base.vector_store import get_vector_store
from app.services.company_memory_service import get_company_memories
from app.core.llm import model
from app.services.odi_service import get_company_decision_history

def retrieve_documents(
    question: str,
    k: int = 3,
    filters: dict | None = None
):
    """Retrieve relevant documents with optional metadata filters."""

    vector_store = get_vector_store()

    return vector_store.similarity_search(
        query=question,
        k=k,
        filter=filters
    )


def generate_rag_answer(
    question: str,
    company_id: int,
    filters: dict | None = None,
    supplier: str | None = None
):
    """Generate answers using documents and company memories."""

    # Retrieve documents from ChromaDB
    documents = retrieve_documents(
        question,
        filters=filters
    )

    # Retrieve historical memories from PostgreSQL
    memories = get_company_memories(
        company_id=company_id,
        memory_type="supplier_history",
        supplier=supplier
    )

    # Retrieve historical business decisions from ODI
    decisions = get_company_decision_history(
        company_id=company_id,
        supplier=supplier,
        decision_type="supplier_selection" if supplier else None
    )

    context_parts = []

    # Add document context
    for doc in documents:
        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page")
        page_number = page + 1 if page is not None else "Unknown"

        context_parts.append(
            f"""
            Document Source: {source}
            Page: {page_number}
            Content: {doc.page_content}
            """
        )

    # Add company memory context
    for memory in memories:
        context_parts.append(
            f"""
            Company Memory: {memory['title']}
            Memory Type: {memory['memory_type']}
            Source: {memory['source']}
            Content: {memory['content']}
            Metadata: {memory['metadata']}
            """
        )

    # Add ODI decision context
    for record in decisions:
        decision = record["decision"]
        outcome = record["outcome"]

        context_parts.append(f"""
            Historical Business Decision:
            Title: {decision['title']}
            Decision Type: {decision['decision_type']}
            Reason: {decision['reason']}
            Expected Outcome: {decision['expected_outcome']}
            Status: {decision['status']}
            Supporting Evidence: {record['evidence']}
            Actual Outcome: {outcome['actual_outcome'] if outcome else 'Not recorded'}
            Result Status: {outcome['result_status'] if outcome else 'Not recorded'}
            Lessons Learned: {outcome['lessons_learned'] if outcome else 'Not recorded'}
            [Company Decision ID: {decision['id']}]
        """)

    if not context_parts:
        return "No relevant company documents or memories were found."

    context = "\n\n".join(context_parts)

    prompt = f"""
    You are EnterpriseIQ AI, a business decision assistant.

    Answer using ONLY the provided context.

    Rules:
    - Do not invent facts.
    - Distinguish current document information from historical memories.
    - Do not treat historical information as current facts.
    - Cite documents using [Source: filename, Page: number].
    - Cite memories using [Company Memory: title].
    - If information is unavailable, clearly say so.
    - Distinguish historical business decisions from current documents.
    - Use historical decisions and their outcomes when relevant.
    - Never assume an old supplier decision is automatically valid today.
    - Cite ODI records using [Company Decision ID: ID].
    - Clearly distinguish expected outcomes from actual outcomes.

    Context:
    {context}

    Question:
    {question}
    """

    response = model.invoke(prompt)

    return response.content
