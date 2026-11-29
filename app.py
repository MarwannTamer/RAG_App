import streamlit as st
from Modules.pdf_utils import extract_text_from_pdf,chunk_text
from Modules.llm import ask_gemini
from Modules.vectordb import retrieve,build_vectordb,get_context

st.title("RAG App with Gemini and ChromaDB")
file = st.file_uploader("uoload a pdf",type=["pdf"])
if file:
    text = extract_text_from_pdf(file)
    chunks = chunk_text(text)
    vectordb = build_vectordb(chunks)
    st.success(f"{len(chunks)} chunks loaded")

    question = st.text_input("enter a question")
    if st.button("Get answer"):
        context = get_context(question,chunks)
        answer = ask_gemini(question,context)
        st.subheader("Retrieved Context: ")
        st.write(context)
        st.subheader("Answer: ")
        st.write(answer)