
import streamlit as st

from src.document_loader import load_document
from src.text_processing import split_text
from src.embeddings import create_embeddings
from src.vector_store import create_vector_store
from src.retriever import retrieve_relevant_chunks
from src.generator import generate_answer


st.set_page_config(
    page_title="NextGen AI NotesBot",
    page_icon="📚",
    layout="wide"
)


# ---------- CUSTOM DESIGN ----------

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FC;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

.hero {
    background: linear-gradient(120deg, #093D83, #0A3F86);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    margin-bottom: 8px;
}

.hero p {
    color: #E5EDFF;
    font-size: 17px;
}

.section-card {
    background: white;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #E1E8F2;
    margin-bottom: 20px;
}

.answer-card {
    background: white;
    padding: 25px;
    border-radius: 16px;
    border-left: 5px solid #FFD21F;
    margin-top: 15px;
}

.source-card {
    background: #EEF4FC;
    padding: 12px 16px;
    border-radius: 10px;
    margin: 8px 0;
}

.stButton > button {
    background-color: #FFD21F;
    color: #093D83;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    min-height: 45px;
}

.stButton > button:hover {
    background-color: #F0C000;
    color: #093D83;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------

st.markdown("""
<div class="hero">
    <h1>📚 NextGen AI NotesBot</h1>
    <p>Your Notes. Your Questions. Intelligent Answers.</p>
    <p>Turn your study materials into an intelligent learning assistant.</p>
</div>
""", unsafe_allow_html=True)


# ---------- UPLOAD SECTION ----------

st.markdown("## 📂 Upload Your Study Materials")

st.markdown("""
<div class="section-card">
    <b>Upload your documents</b><br>
    <span style="color:#64748B">
    Supported formats: PDF, JPG, JPEG and PNG
    </span>
</div>
""", unsafe_allow_html=True)

uploaded_files = st.file_uploader(
    "Choose your notes",
    type=["pdf", "jpg", "jpeg", "png"],
    accept_multiple_files=True,
    max_upload_size=10
)


# ---------- SESSION STATE ----------

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []



# ---------- PROCESS NOTES ----------

if st.button("⚡ Process My Notes", type="primary",
             use_container_width=True):

    if not uploaded_files:
        st.warning("Please upload at least one document.")

    else:
        all_chunks = []

        with st.spinner("Reading your study materials..."):

            for uploaded_file in uploaded_files:

                try:
                    documents = load_document(uploaded_file)

                    for document in documents:
                        chunks = split_text(document["text"])

                        for chunk in chunks:
                            all_chunks.append({
                                "text": chunk,
                                "source": document["source"],
                                "page": document["page"]
                            })

                except Exception as error:
                    st.warning(
                        f"Could not process {uploaded_file.name}: {error}"
                    )

        if not all_chunks:
            st.warning(
                "No readable text found. Please upload a valid PDF or image."
            )

        else:
            with st.spinner("Creating your AI search index..."):

                try:
                    texts = [chunk["text"] for chunk in all_chunks]

                    embeddings = create_embeddings(texts)

                    st.session_state.vector_store = create_vector_store(
                        all_chunks,
                        embeddings
                    )

                    st.success("Your notes are ready! Start asking questions.")
                    st.info(
                        f"Successfully processed {len(all_chunks)} text chunks."
                    )

                except Exception as error:
                    st.error(
                        f"Could not create AI search index: {error}"
                    )


# ---------- QUESTION SECTION ----------

if st.session_state.vector_store is not None:

    st.divider()

    st.markdown("## 💬 Ask Your Notes")

    st.markdown("""
    <div class="section-card">
        <b>Your personal AI study assistant</b><br>
        <span style="color:#64748B">
        Ask questions and get answers from your uploaded notes.
        </span>
    </div>
    """, unsafe_allow_html=True)

    question = st.text_input(
        "Type your question",
        placeholder="Example: What are geomorphic processes?"
    )

    if st.button("🔍 Get Answer", use_container_width=True):

        if not question.strip():
            st.warning("Please enter a question.")

        else:
            try:
                with st.spinner("Searching your notes..."):

                    results = retrieve_relevant_chunks(
                        question,
                        st.session_state.vector_store
                    )

                    answer = generate_answer(question, results)

                st.session_state.chat_history.append({
                    "question": question,
                    "answer": answer
                })

                st.markdown("### ✨ AI Generated Answer")

                st.markdown(
                    f'<div class="answer-card">{answer}</div>',
                    unsafe_allow_html=True
                )

                st.download_button(
                    label="📥 Download Answer",
                    data=answer,
                    file_name="NextGen_AI_NotesBot_Answer.txt",
                    mime="text/plain",
                    use_container_width=True,
                    on_click="ignore"
                )

                if results:

                    st.markdown("### 📖 Source References")

                    for result in results:

                        st.markdown(
                            f"""
                            <div class="source-card">
                                📄 <b>{result['source']}</b>
                                &nbsp; | &nbsp;
                                Page {result['page']}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

            except Exception as error:
                st.error(
                    "Sorry! Unable to generate an answer. "
                    "Please try again later."
                )
                st.caption(f"Technical details: {error}")

# ---------- CHAT HISTORY ----------

if st.session_state.chat_history:

    st.divider()
    st.markdown("## 🕘 Chat History")

    for index, chat in enumerate(
        reversed(st.session_state.chat_history),
        start=1
    ):
        with st.expander(f"Question {index}: {chat['question']}"):

            st.markdown("**Answer:**")
            st.write(chat["answer"])
# ---------- CLEAR NOTES ----------

if st.button("🗑️ Clear Notes", use_container_width=True, key="clear_notes_button"):

    st.session_state.vector_store = None
    st.session_state.chat_history = []

    st.success("Your notes and chat history have been cleared!")

    st.rerun()

# ---------- FOOTER ----------

st.divider()

st.markdown("""
<div style="text-align:center; color:#64748B; padding:15px;">
    <b>NextGen with Bimal</b><br>
    Turning Ideas into Intelligent Digital Solutions.<br>
    © 2026 NextGen AI NotesBot
</div>
""", unsafe_allow_html=True)
