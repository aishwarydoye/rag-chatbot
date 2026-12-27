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

| Component | Choice | Role in Pipeline | Key Reason | Alternatives & Trade-offs |
|---|---|---|---|---|
| **LLM** | **Groq (`openai/gpt-oss-20b`)** via `langchain-groq` | Generates grounded answers and source citations | Ultra-fast LPU inference (~2–3 s) with a generous free tier and explicit timeout/retry handling (`timeout=30, max_retries=2`) | **Gemini Flash** (can hit high-demand `503` spikes), **OpenAI API** (paid), **Ollama** (requires local GPU/RAM unavailable on free cloud tiers) |
| **Embeddings** | **Google Gemini (`gemini-embedding-001`)** via `langchain-google-genai` | Converts document chunks and user queries into 3072-D vectors | Groq has no native embeddings API; Gemini embeddings run over HTTPS with zero local RAM/CPU model footprint | **`sentence-transformers`** (requires downloading/loading PyTorch models in memory, exceeding Render's 512 MB free-tier RAM), **OpenAI Embeddings** (paid) |
| **PDF & Text Parsing** | **`pypdf` + `RecursiveCharacterTextSplitter`** | Extracts page-level text (`source`, `page` metadata) and splits into chunks | Recursive splitting (`chunk_size=500`, `chunk_overlap=100`) breaks on paragraphs/sentences instead of cutting mid-word, preserving context across boundaries | **Fixed `CharacterTextSplitter`** (cuts sentences in half), **OCR (`pytesseract` / `unstructured`)** (heavier system dependencies, needed only for scanned PDFs) |
| **Vector Store** | **Chroma (in-memory)** via `langchain-chroma` | Stores chunk embeddings and runs top-`k` (`k=4`) similarity search | Configured with `hnsw:space: cosine` and per-index UUID collection names (`docs-{uuid}`), needing no external DB server and fitting ephemeral cloud instances | **FAISS** (fast but lower-level metadata filtering), **Pinecone / Qdrant / pgvector** (persistent across restarts, but adds external service setup) |
| **Orchestration** | **LangChain (`langchain-core`, LCEL)** | Composes `PROMPT \| ChatGroq \| StrOutputParser` | Clean declarative pipeline that makes swapping LLM, embedding, or vector store providers a one-line change | **Raw `groq` + `google-genai` SDKs** (fewer dependencies, but more boilerplate for document metadata and vector store wiring) |
| **Interface** | **Streamlit** | Chat UI, sidebar file uploader (`PDF`/`TXT`), and retrieved-chunk inspector | Rapid UI with `st.chat_message`, `st.session_state` chat history, and `@st.cache_resource(max_entries=5)` to avoid re-embedding documents on every question | **Gradio** (similar speed, less customizable chat/expander layout), **FastAPI + React** (full control, much more code) |
| **Config** | **`python-dotenv`** | Loads `.env` overrides (`GROQ_API_KEY`, `GEMINI_API_KEY`, `CHAT_MODEL`, `EMBED_MODEL`) | Keeps secrets and model IDs separate from code while working seamlessly with cloud environment variables | **Hardcoded values / `st.secrets` only** (less portable outside Streamlit Cloud) |

### Why hybrid Groq + Gemini?
Groq's LPU hardware is dedicated to ultra-low-latency LLM inference and does not provide a native text-embedding endpoint. Pairing **Groq (`openai/gpt-oss-20b`)** for generation with **Gemini (`gemini-embedding-001`)** for embeddings keeps both inference and embedding fast, free-tier friendly, and lightweight enough to run inside a 512 MB cloud container without hosting local ML models.

## Setup

Needs Python 3.10 or newer, a Groq API key, and a Gemini API key (for embeddings) from Google AI Studio.

```bash
pip install -r requirements.txt
cp .env.example .env                    # then set GROQ_API_KEY and GEMINI_API_KEY in .env
streamlit run app.py
```

Environment variables (configured in `.env`): `GROQ_API_KEY` (required), `GEMINI_API_KEY` (required), `CHAT_MODEL`, `EMBED_MODEL`.

## Deploy (Render)

This project includes a [render.yaml](render.yaml) Blueprint configured for a Render Python Web Service.

### Option 1: Deploy with Blueprint (`render.yaml`)
1. Push this repository to GitHub (make sure `.env` and `.venv/` are not pushed — they are already in `.gitignore`).
2. Log in to the [Render Dashboard](https://dashboard.render.com/), click **New** → **Blueprint**, and connect your GitHub repository.
3. Render detects `render.yaml` automatically. Enter your secret values when prompted:
   - `GROQ_API_KEY`
   - `GEMINI_API_KEY`
4. Click **Apply** to build and launch the service.

### Option 2: Manual Web Service on Render
1. In the Render Dashboard, click **New** → **Web Service** and select your GitHub repository.
2. Set the service configuration:
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`
3. Under **Environment**, add:
   - `GROQ_API_KEY` = `your-groq-key`
   - `GEMINI_API_KEY` = `your-gemini-key`
   - `CHAT_MODEL` = `openai/gpt-oss-20b`
   - `EMBED_MODEL` = `gemini-embedding-001`
4. Click **Create Web Service**.

> **Note:** On Render's free tier, services spin down after inactivity (causing a brief cold start on the next request), and the in-memory Chroma index rebuilds automatically on restart.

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
