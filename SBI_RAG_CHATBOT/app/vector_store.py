from langchain_chroma import Chroma
from app.embeddings import get_embedding_model

DB_PATH = "./chromadb"
COLLECTION_NAME = "sbi_knowledge_base"

def create_vector_store(chunks):


    vectorstore = load_vector_store()

    ids = [
        f"{doc.metadata.get('document_id', 'unknown')}_{i}"
        for i, doc in enumerate(chunks)
    ]

    vectorstore.add_documents(
        documents=chunks,
        ids=ids
    )

    print("Documents stored in ChromaDB")

    return vectorstore


def load_vector_store():

    embeddings = get_embedding_model()

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=DB_PATH
    )