import streamlit as st
from Modules.pdf_utils import extract_text_from_pdf,chunk_text
from Modules.llm import ask_gemini
from Modules.vectordb import retrieve,build_vectordb,get_context

st.title("RAG App with Gemini and ChromaDB")
file = st.file_uploader("upload a pdf",type=["pdf"])
if file:
    # only process when a new file is uploaded, not on every button click
    if st.session_state.get("file_name") != file.name:
        progress = st.progress(0, text="Extracting text...")
        text = extract_text_from_pdf(file)
        progress.progress(33, text="Splitting into chunks...")
        chunks = chunk_text(text)
        progress.progress(66, text="Building vector database...")
        vectordb = build_vectordb(chunks)
        progress.progress(100, text="Done")
        progress.empty()
        st.session_state["file_name"] = file.name
        st.session_state["chunks"] = chunks

    chunks = st.session_state["chunks"]
    st.success(f"File processed: {len(chunks)} chunks loaded")

    question = st.text_input("enter a question")
    if st.button("Get answer"):
        with st.spinner("Generating answer..."):
            context = get_context(question,chunks)
            answer = ask_gemini(question,context)
        st.subheader("Retrieved Context: ")
        st.write(context)
        st.subheader("Answer: ")
        st.write(answer)