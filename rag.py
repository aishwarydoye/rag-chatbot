"""Basic RAG pipeline with LangChain: load -> split -> embed -> store -> retrieve -> answer."""
import io
import os
import uuid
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
NOT_FOUND = "The available information is insufficient to answer this question."

PROMPT = ChatPromptTemplate.from_template(
    """Answer the question using only the context below.
If the context does not contain the answer, reply exactly: {not_found}
After your answer, on a new line, write "Sources:" followed by the file names and page numbers you used.
Do not write sources if you could not answer.

Context:
{context}

Question: {question}"""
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


# 3 and 4. Create embeddings and store them in Chroma (in memory)
def build_store(documents):
    chunks = split_documents(documents)
    if not chunks:
        raise ValueError("No text found in the documents.")
    embed_model = os.getenv("EMBED_MODEL") or EMBED_MODEL
    return Chroma.from_documents(
        chunks,
        GoogleGenerativeAIEmbeddings(model=embed_model),
        collection_name=f"docs-{uuid.uuid4().hex}",  # keeps each index separate
        collection_metadata={"hnsw:space": "cosine"},
    )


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
    chain = PROMPT | ChatGroq(model=chat_model, timeout=30, max_retries=2) | StrOutputParser()
    reply = chain.invoke({"context": context, "question": question, "not_found": NOT_FOUND})
    return reply.strip(), results
