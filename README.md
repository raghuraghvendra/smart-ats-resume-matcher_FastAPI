# AI Business Intelligence Assistant

An AI-powered Business Intelligence Assistant built using RAG (Retrieval-Augmented Generation) architecture.

The system analyzes business deals, retrieves similar past business cases using semantic search, and generates contextual business insights using LLMs.



# Features

- AI-powered business deal analysis
- Semantic similarity search using embeddings
- Vector database retrieval using FAISS
- FastAPI backend APIs
- Streamlit frontend
- Retrieval-Augmented Generation (RAG) pipeline
- Local embedding generation using Sentence Transformers



# Tech Stack

- Python
- FastAPI
- Streamlit
- FAISS
- Sentence Transformers
- OpenAI-compatible LLM APIs
- REST APIs



# Project Architecture

Frontend (Streamlit)
↓
FastAPI Backend
↓
Retriever (FAISS)
↓
Context Building
↓
LLM Analysis
↓
Response Display



# Installation

## Clone Repository


git clone YOUR_GITHUB_REPO_LINK
cd AI-Business-Intelligence-Assistant




## Install Dependencies


pip install -r requirements.txt






# Run Backend


uvicorn api:app --reload




# Run Frontend


streamlit run app.py



# API Documentation

FastAPI Swagger UI:

http://127.0.0.1:8000/docs


# Future Improvements

- Persistent vector database
- PDF document ingestion
- Multi-user authentication
- Cloud deployment
- Advanced business analytics dashboard



# Author

Raghvendra Singh