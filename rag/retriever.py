import hashlib
import json
import shutil
from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()
KNOWLEDGE_BASE = Path("knowledge_base")
VECTOR_DB = Path("chroma_db")
MANIFEST = VECTOR_DB / "manifest.json"
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")


def _knowledge_hash():
    h = hashlib.sha256()
    for path in sorted(KNOWLEDGE_BASE.glob("*.md")):
        h.update(path.name.encode())
        h.update(path.read_bytes())
    return h.hexdigest()


def load_runbooks():
    return [Document(page_content=p.read_text(encoding="utf-8"), metadata={"source": p.name})
            for p in sorted(KNOWLEDGE_BASE.glob("*.md"))]


def build_vector_store():
    if VECTOR_DB.exists():
        shutil.rmtree(VECTOR_DB)
    docs = load_runbooks()
    chunks = RecursiveCharacterTextSplitter(chunk_size=650, chunk_overlap=100).split_documents(docs)
    store = Chroma.from_documents(chunks, embeddings, persist_directory=str(VECTOR_DB))
    VECTOR_DB.mkdir(exist_ok=True)
    MANIFEST.write_text(json.dumps({"knowledge_hash": _knowledge_hash()}), encoding="utf-8")
    return store


def get_vector_store():
    current = _knowledge_hash()
    if not MANIFEST.exists():
        return build_vector_store()
    try:
        saved = json.loads(MANIFEST.read_text(encoding="utf-8")).get("knowledge_hash")
    except Exception:
        saved = None
    if saved != current:
        return build_vector_store()
    return Chroma(persist_directory=str(VECTOR_DB), embedding_function=embeddings)


def search_runbooks(query, k=3):
    return get_vector_store().similarity_search(query, k=k)
