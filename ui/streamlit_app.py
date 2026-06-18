import streamlit as st
from app.bedrock_rag import ask_knowledge_base

st.set_page_config(
    page_title="AWS Bedrock RAG Knowledge Base",
    page_icon="📚"
)

st.title("📚 AWS Bedrock RAG Knowledge Base")
st.caption("Ask questions from the customer support FAQ knowledge base.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("Ask a question about the customer support policy...")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    answer = ask_knowledge_base(question)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)