import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from src.config import VECTOR_STORE_DIR, EMBEDDING_MODEL

def generate_mock_data():
    """Generates mock data so the reviewer can test immediately."""
    os.makedirs("./data", exist_ok=True)
    docs = {
        "Q1_Report.txt": "Q1 Revenue was $1.2M. Key risks included supply chain delays in Asia. Underperforming department: Marketing, due to high ad spend with low conversion.",
        "Q2_Report.txt": "Q2 Revenue increased to $1.5M. Supply chain risks mitigated. Engineering department excelled, launching the new AI product ahead of schedule.",
        "Strategy_Note.txt": "Our primary goal for the fiscal year is to stabilize revenue growth at 20% quarter-over-quarter and reduce dependency on external hardware vendors."
    }
    for filename, content in docs.items():
        filepath = os.path.join("./data", filename)
        if not os.path.exists(filepath):
            with open(filepath, "w") as f:
                f.write(content)

def ingest_documents():
    print("Checking for data...")
    generate_mock_data()
    
    print("Loading documents...")
    loader = DirectoryLoader("./data", glob="**/*.txt", loader_cls=TextLoader)
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = text_splitter.split_documents(documents)

    print(f"Creating vector store with {len(chunks)} chunks...")
    embeddings = GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL)
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=VECTOR_STORE_DIR
    )
    print("Ingestion complete.")
    return vector_store

if __name__ == "__main__":
    ingest_documents()