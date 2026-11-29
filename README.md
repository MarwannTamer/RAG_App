# RAG Project
user [pdf]--> chat [pdf]
user [query] --> Embedding [vectors] --> save it [vector database]
pdf [docs] --> Embedding [vectors] --> save it [vector database]
model [similarity_best_mactch]
context [query + retrieved text] --> llm model --> generate response

# Features
pdf ingestion (text extract)
embedding generation for document content
vector database to store document embedding
context aware retrieval for user query
prompt-based response generation

## How to use the repo?
1- Clone repo on yiur computer
2- Copy content of `.env.example` to your own `.env` file:
```cp .env.example .env```

## Issues
[Task] create pdf_utils file
- Description:
    1) extract text from pdf
    2) chunking

[Task] Create embedding.py file
- Description
    1) load embedding model
    2) text --> vectors

[Task] create vector database file
- Description:
    - Create client
    - create collection
    - add docs embedding vectors to the database
Database[chromadb]

[Task] create llm file
- Use Gemini API

[Task] Create best prompt
- use prompt engineering techniques

[Task] Create App
- Use streamlit

## Project structure
Modules/
    __initi__.py
    pdf_utils.py
    embedding.py
    llm.py
    vectordb.py

Prompts/
    prompt.txt

.env
README.md
requiremnts.txt