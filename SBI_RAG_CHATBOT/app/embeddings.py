from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)

def get_embedding_model():

    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-m3",
        model_kwargs={
            "device": "cpu"
        },
        encode_kwargs={
            "normalize_embeddings": True
        }
    )

    return embeddings
