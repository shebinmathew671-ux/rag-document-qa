# 📘 Production RAG System

A production-level Document Question Answering System built using Retrieval-Augmented Generation (RAG).

This application allows users to upload PDF documents and ask questions based on the uploaded content using semantic retrieval and Large Language Models (LLMs).

---

# 🚀 Features

- Multi-PDF Upload Support
- PDF Parsing and Text Extraction
- Semantic Chunking
- Sentence Transformer Embeddings
- FAISS Vector Database
- Semantic Similarity Search
- Retrieval-Augmented Generation (RAG)
- Groq-hosted Llama 3 Integration
- Grounded Responses
- Citation Support
- FastAPI Backend
- Streamlit Frontend
- Modular Production Architecture

---

# 🛠️ Tech Stack

## Backend
- Python
- FastAPI
- LangChain
- FAISS
- SentenceTransformers
- Groq LLM API

## Frontend
- Streamlit

## Embedding Model
- all-MiniLM-L6-v2

## LLM
- Llama 3.3 70B Versatile (Groq)

---

# 🏗️ Project Architecture

```text
User Uploads PDF
        │
        ▼
FastAPI Upload API
        │
        ▼
PDF Parsing
        │
        ▼
Semantic Chunking
        │
        ▼
Embedding Generation
        │
        ▼
FAISS Vector Database
        │
        ▼
User Question
        │
        ▼
Semantic Retrieval
        │
        ▼
Groq Llama 3
        │
        ▼
Grounded Answer Generation
        │
        ▼
Streamlit Frontend