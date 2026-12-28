# RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that answers questions
from a PDF document and cites the source page for every answer.

## How it works

1. **PDF Loader** — extracts text page by page, keeping page numbers
2. **Chunker** — splits text into 800-character chunks with 100-character overlap
3. **Embeddings** — HuggingFace `all-MiniLM-L6-v2` converts chunks into vectors
4. **Vector Store** — ChromaDB stores the vectors for fast similarity search
5. **Retriever** — finds the 3 most relevant chunks for a question
6. **LLM** — Groq (`openai/gpt-oss-20b`) writes the answer using only
   the retrieved context, and says "I don't know" if the answer is
   not in the document
7. **UI** — Streamlit chat interface with source page citation

## Tech Stack

- Python, LangChain, ChromaDB
- HuggingFace Embeddings, Groq LLM
- Streamlit, uv

## Setup

```bash
uv sync