# AI/ML Document Chatbot (RAG)

A document-based RAG chatbot that answers questions from PDF/TXT study notes, rewrites follow-up questions using recent chat history, cites its sources, and clearly states when the available information is insufficient.

## Architecture

```mermaid
flowchart TD
    A[PDF / TXT documents] --> B[Extract text with pypdf]
    B --> C[LangChain text splitter]
    C --> D[Gemini embeddings]
    D --> E[(Chroma on disk)]
    Q[User question] --> R[Rewrite follow-up with chat history]
    H0[Recent chat history] --> R
    R --> F[Question embedding]
    F --> E
    E --> G[Top 4 chunks]
    G --> H[Groq LLM]
    R --> H
    H --> I[Answer with sources]
```

## Technology choices

| Component | Choice | Role in Pipeline | Key Reason | Alternatives & Trade-offs |
|---|---|---|---|---|
| **LLM** | **Groq (`openai/gpt-oss-20b`)** via `langchain-groq` | Rewrites follow-up queries and generates grounded answers with source citations | `openai/gpt-oss-20b` is an open-weight 20B OpenAI model hosted on Groq LPUs: fast (~2–3 s answers), free-tier friendly, and strong at following RAG prompt rules and citing sources accurately without the latency/cost of larger models | **Gemini Flash** (can hit high-demand `503` spikes), **OpenAI API** (paid), **Ollama** (requires local GPU/RAM unavailable on free cloud tiers) |
| **Embeddings** | **Google Gemini (`gemini-embedding-001`)** via `langchain-google-genai` | Converts document chunks and user queries into 3072-D vectors | Groq has no native embeddings API; `gemini-embedding-001` is Google's dedicated embedding model with high semantic accuracy on technical/ML concepts, free-tier API access, and zero local RAM/CPU model footprint | **`sentence-transformers`** (requires downloading/loading PyTorch models in memory, exceeding Render's 512 MB free-tier RAM), **OpenAI Embeddings** (paid) |
| **PDF & Text Parsing** | **`pypdf` + `RecursiveCharacterTextSplitter`** | Extracts page-level text (`source`, `page` metadata) and splits into chunks | Recursive splitting (`chunk_size=500`, `chunk_overlap=100`) breaks on paragraphs/sentences instead of cutting mid-word, preserving context across boundaries | **Fixed `CharacterTextSplitter`** (cuts sentences in half), **OCR (`pytesseract` / `unstructured`)** (heavier system dependencies, needed only for scanned PDFs) |
| **Vector Store** | **Chroma (disk-persisted)** via `langchain-chroma` | Stores chunk embeddings on disk in `chroma_db/` and runs top-`k` (`k=4`) similarity search | Persists embeddings locally across restarts with zero external DB server setup so unchanged documents are not re-embedded | **FAISS** (fast but lower-level metadata filtering), **Pinecone / Qdrant / pgvector** (persistent across cloud restarts, but adds external service setup) |
| **Orchestration** | **LangChain (`langchain-core`, LCEL)** | Composes `PROMPT \| ChatGroq \| StrOutputParser` | Clean declarative pipeline that makes swapping LLM, embedding, or vector store providers a one-line change | **Raw `groq` + `google-genai` SDKs** (fewer dependencies, but more boilerplate for document metadata and vector store wiring) |
| **Interface** | **Streamlit** | Chat UI, sidebar file uploader (`PDF`/`TXT`), and retrieved-chunk inspector | Rapid UI with `st.chat_message`, `st.session_state` chat history, and `@st.cache_resource(max_entries=5)` to avoid re-embedding documents on every question | **Gradio** (similar speed, less customizable chat/expander layout), **FastAPI + React** (full control, much more code) |
| **Config** | **`python-dotenv`** | Loads `.env` overrides (`GROQ_API_KEY`, `GEMINI_API_KEY`, `CHAT_MODEL`, `EMBED_MODEL`) | Keeps secrets and model IDs separate from code while working seamlessly with cloud environment variables | **Hardcoded values / `st.secrets` only** (less portable outside Streamlit Cloud) |

### Why hybrid Groq + Gemini (`openai/gpt-oss-20b` + `gemini-embedding-001`)?
- **Why `openai/gpt-oss-20b` on Groq:** A 20B-parameter model hits the sweet spot for RAG — smart enough to extract exact facts, follow strict "reply `not_found` if missing" rules, and list page sources reliably, while small enough to run at high speed on Groq's free tier.
- **Why `gemini-embedding-001`:** Groq only runs chat/generation models and does not offer an embeddings endpoint. Google's `gemini-embedding-001` provides strong semantic search quality over HTTPS with a free tier, avoiding heavy local embedding models in memory.

## Setup

Needs Python 3.10 or newer, a Groq API key, and a Gemini API key (for embeddings) from Google AI Studio.

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1                # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env                    # then set GROQ_API_KEY and GEMINI_API_KEY in .env
streamlit run app.py
```

Environment variables (configured in `.env`): `GROQ_API_KEY` (required), `GEMINI_API_KEY` (required), `CHAT_MODEL`, `EMBED_MODEL`.

## Deploy (Render)

1. Push this repository to GitHub (`.env`, `.venv/`, and `chroma_db/` are already excluded by `.gitignore`).
2. In the [Render Dashboard](https://dashboard.render.com/), click **New** → **Web Service** and select your GitHub repository.
3. Set the service configuration:
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`
4. Under **Environment**, add:
   - `GROQ_API_KEY` = `your-groq-key`
   - `GEMINI_API_KEY` = `your-gemini-key`
   - `CHAT_MODEL` = `openai/gpt-oss-20b`
   - `EMBED_MODEL` = `gemini-embedding-001`
5. Click **Create Web Service**.

> **Note (simple explanation):** On Render's free plan, if nobody opens your app for ~15 minutes, Render puts the server to sleep to save resources. The next time someone visits, it takes ~30–60 seconds to wake back up, and because Render's free-tier disk resets when a service restarts, the app automatically re-reads and re-embeds the PDFs in `data/` when it wakes up (locally, `chroma_db/` stays saved on disk so restarts are instant).

## Testing & Improvements

Run the 12-question evaluation suite (covering single-document questions, follow-up questions, multi-section questions, and out-of-scope questions):

```bash
python test_questions.py before   # baseline pipeline (rag.py) -> docs/results_before.md
python test_questions.py after    # improved pipeline (rag_improved.py) -> docs/results_after.md
```

* **Baseline results:** [docs/results_before.md](docs/results_before.md)
* **After-improvement results:** [docs/results_after.md](docs/results_after.md)
* **Improvement note (implemented + 2 suggested future improvements):** [docs/improvement.md](docs/improvement.md)

## Example Conversations (Screenshots)

1. **In-Document + Follow-Up Question** (`02_deep_learning.pdf`):  
   ![In-document and follow-up question](docs/screenshots/01_followup_learning_rate.png)
2. **Multi-Section Question** (`04_model_evaluation.pdf`):  
   ![Multi-section overfitting question](docs/screenshots/02_multi_section_overfitting.png)
3. **Multi-Section RAG Question** (`03_llm_and_rag.pdf`):  
   ![Embeddings and chunking question](docs/screenshots/03_multi_section_embeddings_chunking.png)
4. **Out-of-Scope Question (No Hallucination)**:  
   ![Out-of-scope refusal](docs/screenshots/04_out_of_scope_random_forest.png)

## Assumptions and limitations

- The documents in `data/` are sample study notes.
- Local embeddings are saved to `chroma_db/`, while Render free-tier restarts rebuild the index from `data/`.
- Scanned PDFs (images of text) are not supported.
- Follow-up questions are rewritten using the last 3 chat turns (`rag_improved.py`).
- Free tier rate limits apply.
- Uploaded text is sent to the Groq and Gemini APIs, so do not upload private documents.
