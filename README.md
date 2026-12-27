# AI/ML Document Chatbot (RAG)

A chatbot that answers questions from documents, shows its sources and says when the information is not available.

## Architecture

```mermaid
flowchart TD
    A[PDF documents] --> B[Extract text with pypdf]
    B --> C[LangChain text splitter]
    C --> D[Gemini embeddings]
    D --> E[(Chroma)]
    Q[User question] --> F[Question embedding]
    F --> E
    E --> G[Top 4 chunks]
    G --> H[Groq LLM]
    Q --> H
    H --> I[Answer with sources]
```

## Technology choices

| Part | Choice | Why | Alternative |
|---|---|---|---|
| LLM | Groq (`openai/gpt-oss-20b`) | Fast inference with a free tier | Gemini Flash / OpenAI |
| Embeddings | gemini-embedding-001 | No local model to host | sentence-transformers (needs more memory) |
| Framework | LangChain | Ready building blocks that are easy to swap | Plain Python (less to install) |
| Vector store | Chroma (in memory) | Simple, no server, works with LangChain | FAISS (fast similarity search library) |
| Interface | Streamlit | Chat UI in little code | Gradio |

## Setup

Needs Python 3.10 or newer, a Groq API key, and a Gemini API key (for embeddings) from Google AI Studio.

```bash
pip install -r requirements.txt
cp .env.example .env                    # then set GROQ_API_KEY and GEMINI_API_KEY in .env
streamlit run app.py
```

Environment variables (configured in `.env`): `GROQ_API_KEY` (required), `GEMINI_API_KEY` (required), `CHAT_MODEL`, `EMBED_MODEL`.

## Deploy (Streamlit Community Cloud)

1. Push this folder to a GitHub repository.
2. On share.streamlit.io, create an app from the repository with `app.py` as the main file.
3. In the app's Secrets, add `GROQ_API_KEY = "your-groq-key"` and `GEMINI_API_KEY = "your-gemini-key"`.

Never commit your API key.

## Testing

```bash
python test_questions.py before
```

Saves the answers to 8 questions in `results_before.md`.

## Assumptions and limitations

- The documents in `data/` are sample study notes.
- The index is rebuilt in memory when the app restarts.
- Scanned PDFs (images of text) are not supported.
- Each question is answered on its own; earlier chat messages are not used.
- Free tier rate limits apply.
- Uploaded text is sent to the Groq and Gemini APIs, so do not upload private documents.
