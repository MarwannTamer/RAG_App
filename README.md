# 📄 RAG App with Gemini and ChromaDB

A Retrieval-Augmented Generation (RAG) app. Upload a PDF, ask questions about it, and get answers grounded in the document's content.

## ✨ Features

- PDF ingestion (text extraction + chunking)
- Embedding generation for document content
- Vector database (ChromaDB) to store document embeddings
- Context-aware retrieval for user queries
- Prompt-based response generation with Gemini
- Simple Streamlit UI

## 🧠 How it works

```mermaid
flowchart LR
    A[PDF] --> B[Extract text and chunk]
    B --> C[Embedding model]
    C --> D[(Vector DB)]
    Q[User query] --> E[Embedding model]
    E --> F[Similarity search]
    D --> F
    F --> G[Context: query + retrieved text]
    G --> H[Gemini LLM]
    H --> I[Answer]
```

1. The PDF is split into chunks, embedded, and stored in the vector database.
2. The user's question is embedded and matched against the stored chunks.
3. The best matches are combined with the question into a prompt.
4. The LLM generates an answer from that context.

## 📁 Project structure

```
RAG_App/
├── Modules/
│   ├── pdf_utils.py    # text extraction + chunking
│   ├── embedding.py    # embedding model, text -> vectors
│   ├── vectordb.py     # ChromaDB client, collection, retrieval
│   └── llm.py          # Gemini API calls
├── Prompts/
│   └── prompt.txt      # prompt template
├── app.py              # Streamlit app
├── .env.example
├── requirements.txt
└── README.md
```

## 🚀 Getting started

1. Clone the repo to your computer.
2. Create your own `.env` file from the example:
   ```bash
   cp .env.example .env
   ```
3. Add your Gemini API key to `.env`.
4. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the app:
   ```bash
   streamlit run app.py
   ```

## ✅ Tasks

- [ ] **`pdf_utils.py`**: extract text from PDF, chunking
- [ ] **`embedding.py`**: load embedding model, convert text to vectors
- [ ] **`vectordb.py`** (ChromaDB): create client, create collection, add document embeddings
- [ ] **`llm.py`**: connect to the Gemini API
- [ ] **`prompt.txt`**: write the best prompt using prompt engineering techniques
- [ ] **`app.py`**: build the UI with Streamlit