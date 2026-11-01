
from openai import OpenAI
from dotenv import load_dotenv
import os

from app.retriever import retrieve_documents
from app.prompt import SYSTEM_PROMPT

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def ask_sbi(question,chat_history=""):

    documents = retrieve_documents(question)

    if not documents:
        return {
            "answer": "No relevant SBI documents were found.",
            "sources": []
        }

    context = "\n\n".join(
        [
            f"""
            SOURCE: {doc.metadata.get('filename')}
            CATEGORY: {doc.metadata.get('category')}
            CONTENT:
            {doc.page_content}
            """
            for doc in documents
        ]
    )

    prompt = SYSTEM_PROMPT.format(
        context=context,
        question=question,
        chat_history=chat_history
    )

    response = client.chat.completions.create(
        model=os.getenv(
            "LLM_MODEL",
            "gpt-4o"
        ),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    answer = response.choices[0].message.content

    sources = list(set(
        doc.metadata.get("filename", "Unknown")
        for doc in documents
    ))

    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    question = input("Ask SBI chatbot: ")

    result = ask_sbi(question)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")
    for source in result["sources"]:
        print(source)
