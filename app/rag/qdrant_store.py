import uuid
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from app.config import QDRANT_COLLECTION, VECTOR_DIM
from app.rag.embedder import embed

_client = None
_initialized = False


def _get_client():
    global _client
    if _client is None:
        _client = QdrantClient(":memory:")
    return _client


def init_collection():
    global _initialized
    if _initialized:
        return
    client = _get_client()
    collections = [c.name for c in client.get_collections().collections]
    if QDRANT_COLLECTION not in collections:
        client.create_collection(
            collection_name=QDRANT_COLLECTION,
            vectors_config=VectorParams(size=VECTOR_DIM, distance=Distance.COSINE),
        )
    _initialized = True


def clear_collection():
    client = _get_client()
    try:
        client.delete_collection(QDRANT_COLLECTION)
    except Exception:
        pass
    global _initialized
    _initialized = False
    init_collection()


def index_chunks(chunks: list[dict]):
    if not chunks:
        return
    init_collection()
    client = _get_client()
    texts = [c["text"] for c in chunks]
    vectors = [embed(t) for t in texts]
    points = []
    for i, chunk in enumerate(chunks):
        payload = {k: v for k, v in chunk.items() if k != "text"}
        payload["text"] = chunk["text"]
        points.append(PointStruct(id=str(uuid.uuid4()), vector=vectors[i], payload=payload))
    client.upsert(collection_name=QDRANT_COLLECTION, points=points)


def search(query_text: str, top_k: int = 5, score_threshold: float = 0.6) -> list[dict]:
    init_collection()
    client = _get_client()
    query_vector = embed(query_text)
    results = client.query_points(
        collection_name=QDRANT_COLLECTION,
        query=query_vector,
        limit=top_k,
        score_threshold=None,
        with_payload=True,
    )
    return [r.payload for r in results.points if r.payload]
