from app.rag.qdrant_store import clear_collection, index_chunks
from app.knowledge.base_content import get_all_chunks


def seed_knowledge_base():
    clear_collection()
    chunks = get_all_chunks()
    index_chunks(chunks)
    return len(chunks)
