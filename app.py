import os
from dotenv import load_dotenv
import streamlit as st

import rag_improved as rag

load_dotenv(override=True)

st.set_page_config(page_title="AI/ML Document Chatbot")
st.title("AI/ML Document Chatbot")

# Read keys from environment variables (e.g., .env or Render), falling back to Streamlit Secrets if present
for key in ("GROQ_API_KEY", "GEMINI_API_KEY"):
    if not os.getenv(key):
        try:
            os.environ[key] = st.secrets[key]
        except (KeyError, FileNotFoundError):
            pass

missing = [key for key in ("GROQ_API_KEY", "GEMINI_API_KEY") if not os.getenv(key)]
if missing:
    st.error(f"{', '.join(missing)} is not set. See the README.")
    st.stop()


@st.cache_resource(show_spinner="Reading documents...", max_entries=5)
def get_store(files):
    documents = rag.load_folder()
    for name, data in files:
        documents += rag.load_file(name, data)
    return rag.build_store(documents)


uploads = st.sidebar.file_uploader(
    "Add your own PDF or TXT files", type=["pdf", "txt"], accept_multiple_files=True
)
files = tuple((f.name, f.getvalue()) for f in uploads or [])
names = [path.name for path in sorted(rag.DATA_DIR.glob("*.pdf"))] + [name for name, _ in files]
st.sidebar.markdown("**Documents in use:**\n" + "\n".join(f"- {name}" for name in names))


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("results"):
            with st.expander("Retrieved text"):
                for r in message["results"]:
                    st.markdown(f"**{r['source']}** , page {r['page']} (score {r['score']:.2f})")
                    st.text(r["text"])


history = st.session_state.setdefault("history", [])
for message in history:
    show(message)

if question := st.chat_input("Ask a question about the documents"):
    history.append({"role": "user", "content": question})
    show(history[-1])
    try:
        chat_pairs = [
            (history[i]["content"], history[i + 1]["content"])
            for i in range(len(history) - 2)
            if history[i]["role"] == "user"
            and history[i + 1]["role"] == "assistant"
            and "results" in history[i + 1]
        ]
        with st.spinner("Thinking..."):
            reply, results = rag.answer(get_store(files), question, history=chat_pairs)
        history.append({"role": "assistant", "content": reply, "results": results})
    except Exception as error:
        history.append({"role": "assistant", "content": f"Something went wrong: {error}"})
    show(history[-1])
