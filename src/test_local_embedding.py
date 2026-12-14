
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

embedding = model.encode("This is a test note.")

print("Local embedding model is working!")
print("Embedding dimensions:", len(embedding))
