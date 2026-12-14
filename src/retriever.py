
from src.embeddings import create_query_embedding
from src.vector_store import search_similar_chunks
from src.config import TOP_K


def retrieve_relevant_chunks(question, vector_store):
    """Retrieve the most relevant notes for a question."""

    query_embedding = create_query_embedding(question)

    results = search_similar_chunks(
        query_embedding=query_embedding,
        vector_store=vector_store,
        top_k=TOP_K
    )

    return results
