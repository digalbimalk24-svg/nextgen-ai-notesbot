
from sentence_transformers import SentenceTransformer

_model = None


def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    return _model


def create_embeddings(texts):
    """Create local embeddings for text chunks."""

    if not texts:
        return []

    model = get_model()

    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True
    )

    return embeddings.tolist()


def create_query_embedding(query):
    """Create local embedding for the user's question."""

    model = get_model()

    embedding = model.encode(
        query,
        convert_to_numpy=True
    )

    return embedding.tolist()
