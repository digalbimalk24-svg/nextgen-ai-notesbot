
from google import genai

from src.config import GEMINI_API_KEY, CHAT_MODEL


def generate_answer(question, retrieved_chunks):
    """Generate an answer using only the uploaded notes."""

    if not GEMINI_API_KEY:
        raise ValueError("Gemini API key is not configured.")

    if not retrieved_chunks:
       return "The answer is not available in your uploaded notes."

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)

        context_parts = []

        for chunk in retrieved_chunks:
            context_parts.append(
                f"Source: {chunk['source']}, "
                f"Page: {chunk['page']}\n"
                f"Content: {chunk['text']}"
            )

        context = "\n\n".join(context_parts)

        prompt = f"""
You are NextGen AI NotesBot.

Answer the user's question using ONLY the provided notes.

Rules:
1. Do not use outside knowledge.
2. If the answer is not available in the notes, reply exactly:
  The answer is not available in your uploaded notes.
3. Give a clear and simple answer.
4. Do not invent facts or sources.

UPLOADED NOTES:
{context}

USER QUESTION:
{question}
"""

        response = client.models.generate_content(
            model=CHAT_MODEL,
            contents=prompt
        )

        if not response.text:
           return "The answer is not available in your uploaded notes."

        return response.text

    except Exception as error:
        raise RuntimeError(
            f"Gemini API request failed: {error}"
        ) from error
