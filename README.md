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