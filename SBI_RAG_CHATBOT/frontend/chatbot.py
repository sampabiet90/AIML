import streamlit as st
from app.rag_pipeline import ask_sbi

st.set_page_config(
    page_title="SBI RAG Assistant",
    page_icon="🏦"
)

st.title("🏦 SBI Banking Assistant")

st.caption(
    "Ask questions about SBI products, services and banking."
)

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:

    st.title("Chat History")

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.write("**Knowledge Base:** ChromaDB")
    st.write("**Retrieval:** SBI Documents")


# Display previous conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        # Display sources for assistant responses
        if message["role"] == "assistant" and message.get("sources"):

            with st.expander("📚 View Sources"):

                for source in message["sources"]:
                    st.write(f"📄 {source}")


# User input
question = st.chat_input(
    "Ask your SBI banking question..."
)


if question:

    # Display user question
    with st.chat_message("user"):

        st.markdown(question)

    # Store user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Prepare previous conversation history
    chat_history = "\n".join([
        f"{message['role']}: {message['content']}"
        for message in st.session_state.messages[:-1]
    ])

    # Generate RAG response
    with st.chat_message("assistant"):

        with st.spinner("Searching SBI knowledge base..."):

            try:

                # Pass question and conversation history
                result = ask_sbi(
                    question,
                    chat_history=chat_history
                )

                answer = result["answer"]
                sources = result.get("sources", [])

                st.markdown(answer)

                # Display sources
                if sources:

                    with st.expander("📚 View Sources"):

                        for source in sources:
                            st.write(f"📄 {source}")

                # Store assistant response and sources
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:

                st.error(f"Error: {str(e)}")