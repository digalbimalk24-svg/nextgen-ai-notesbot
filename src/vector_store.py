
import numpy as np


def create_vector_store(chunks, embeddings):
    """Store text chunks and their embeddings."""

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match.")

    return {
        "chunks": chunks,
        "embeddings": np.array(embeddings, dtype=np.float32)
    }


def search_similar_chunks(query_embedding, vector_store, top_k=4):
    """Find the most relevant text chunks using cosine similarity."""

    chunks = vector_store["chunks"]
    embeddings = vector_store["embeddings"]

    if not chunks or len(embeddings) == 0:
        return []

    query_vector = np.array(query_embedding, dtype=np.float32)

    query_norm = np.linalg.norm(query_vector)
    embedding_norms = np.linalg.norm(embeddings, axis=1)

    if query_norm == 0:
        return []

    similarities = np.dot(embeddings, query_vector) / (
        embedding_norms * query_norm + 1e-10
    )

    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in top_indices:
        results.append({
            "text": chunks[index]["text"],
            "source": chunks[index]["source"],
            "page": chunks[index]["page"],
            "score": float(similarities[index])
        })

    return results
