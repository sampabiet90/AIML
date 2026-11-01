from app.document_loader import load_md_documents
from app.text_splitter import split_documents
from app.vector_store import create_vector_store

def run_ingestion():

    print("Step 1: Loading documents")

    documents = load_md_documents()

    print("Step 2: Splitting documents")

    chunks = split_documents(documents)

    print("Step 3: Creating vector database")

    vectorstore = create_vector_store(chunks)

    print("Ingestion completed successfully!")

    return vectorstore


if __name__ == "__main__":
    run_ingestion()