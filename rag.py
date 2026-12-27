"""Basic RAG pipeline with LangChain: load -> split -> embed -> store -> retrieve -> answer."""
import hashlib
import io
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

load_dotenv(override=True)

CHAT_MODEL = os.getenv("CHAT_MODEL") or "openai/gpt-oss-20b"
EMBED_MODEL = os.getenv("EMBED_MODEL") or "gemini-embedding-001"
DATA_DIR = Path(__file__).parent / "data"
CHROMA_DIR = Path(__file__).parent / "chroma_db"
NOT_FOUND = "The available information is insufficient to answer this question."

PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a strict document Q&A assistant.
Answer the user's question using ONLY facts explicitly stated in the provided Context.
Do NOT use prior knowledge, outside facts, or assumptions—even if a term from the question appears briefly in the Context without being defined or explained.
If the Context does not contain enough information to answer the question, reply exactly: {not_found}
Otherwise, write a clear answer and, on a new line at the end, write "Sources:" followed by the file names and page numbers you used. Do not write sources if you replied with the not-found message.""",
        ),
        (
            "human",
            """Context:
{context}

Question: {question}""",
        ),
    ]
)


# 1. Load documents (one Document per page)
def load_file(name, data):
    if name.lower().endswith(".pdf"):
        pages = [page.extract_text() or "" for page in PdfReader(io.BytesIO(data)).pages]
    else:
        pages = [data.decode("utf-8", errors="ignore")]
    return [
        Document(page_content=text, metadata={"source": name, "page": number})
        for number, text in enumerate(pages, start=1)
        if text.strip()
    ]


def load_folder(folder=DATA_DIR):
    documents = []
    for path in sorted(Path(folder).glob("*.pdf")):
        documents += load_file(path.name, path.read_bytes())
    return documents


# 2. Split into chunks (recursive on paragraphs/sentences with overlap)
def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    return splitter.split_documents(documents)


def _collection_name(chunks, embed_model):
    hasher = hashlib.sha256(embed_model.encode("utf-8"))
    for chunk in chunks:
        hasher.update(chunk.metadata["source"].encode("utf-8"))
        hasher.update(str(chunk.metadata["page"]).encode("utf-8"))
        hasher.update(chunk.page_content.encode("utf-8"))
    return f"docs-{hasher.hexdigest()[:12]}"


# 3 and 4. Create embeddings and store them in Chroma (persisted on disk)
def build_store(documents):
    chunks = split_documents(documents)
    if not chunks:
        raise ValueError("No text found in the documents.")
    embed_model = os.getenv("EMBED_MODEL") or EMBED_MODEL
    store = Chroma(
        collection_name=_collection_name(chunks, embed_model),
        persist_directory=str(CHROMA_DIR),
        embedding_function=GoogleGenerativeAIEmbeddings(model=embed_model),
        collection_metadata={"hnsw:space": "cosine"},
    )
    if store._collection.count() != len(chunks):
        if store._collection.count() > 0:
            store.reset_collection()
        store.add_documents(chunks)
    return store


# 5. Find the closest chunks
def retrieve(store, question, k=4):
    return [
        {
            "text": doc.page_content,
            "source": doc.metadata["source"],
            "page": doc.metadata["page"],
            "score": 1 - distance,  # cosine similarity: higher is better
        }
        for doc, distance in store.similarity_search_with_score(question, k=k)
    ]


# 6. Ask the LLM
def answer(store, question):
    results = retrieve(store, question)
    context = "\n\n".join(
        f"[Source: {r['source']}, page {r['page']}]\n{r['text']}" for r in results
    )
    chat_model = os.getenv("CHAT_MODEL") or CHAT_MODEL
    chain = (
        PROMPT
        | ChatGroq(model=chat_model, temperature=0, timeout=30, max_retries=2)
        | StrOutputParser()
    )
    reply = chain.invoke({"context": context, "question": question, "not_found": NOT_FOUND})
    return reply.strip(), results
