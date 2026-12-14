
import os
from dotenv import load_dotenv

load_dotenv()

# Read API key from environment or Streamlit Secrets
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    try:
        import streamlit as st
        GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        GEMINI_API_KEY = None

CHAT_MODEL = "gemini-3.5-flash-lite"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 150
TOP_K = 4

STORAGE_DIR = "storage"
