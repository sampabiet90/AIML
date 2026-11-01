
from app.vector_store import load_vector_store

def get_retriever():

    vectorstore = load_vector_store()

    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": 5
        }
    )

    return retriever


def retrieve_documents(question):

    retriever = get_retriever()

    results = retriever.invoke(question)

    for index, doc in enumerate(results):

        print(f"\nResult {index + 1}")
        print("Source:", doc.metadata.get("source"))
        print("Category:", doc.metadata.get("category"))
        print("Content:", doc.page_content[:300])

    return results
