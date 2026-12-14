
from google import genai
from src.config import GEMINI_API_KEY, EMBED_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)

response = client.models.embed_content(
    model=EMBED_MODEL,
    contents="This is a test note.",
    config={"task_type": "RETRIEVAL_DOCUMENT"}
)

print("Gemini Embedding API connected successfully!")
