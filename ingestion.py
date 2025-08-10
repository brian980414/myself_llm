from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import Docx2txtLoader, PyPDFLoader, TextLoader
from langchain_openai import OpenAIEmbeddings
from langchain.vectorstores import Chroma

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

def load_docs(file_path: Path):
    if not file_path.exists():
        raise FileNotFoundError(f"No existe: {file_path}")

    suffix = file_path.suffix.lower()
    if suffix == ".docx":
        loader = Docx2txtLoader(str(file_path))
    elif suffix == ".pdf":
        loader = PyPDFLoader(str(file_path))
    elif suffix == ".txt":
        loader = TextLoader(str(file_path), encoding="utf-8")
    else:
        raise ValueError(f"Extensión no soportada: {suffix} (usa .txt, .docx o .pdf)")

    return loader.load()

def start_ingestion():
    file_path = Path("data_source.txt")
    #file_path = Path("../AI Agent inforamtion.docx")

    raw_docs = load_docs(file_path)
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=50
    )
    documents = splitter.split_documents(raw_docs)

    for doc in documents:
        src = doc.metadata.get("source", "")
        doc.metadata["source"] = str(Path(src).name)

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        collection_name="langchain-doc-index",
        persist_directory="./chroma_db"
    )

if __name__ == "__main__":
    start_ingestion()
