# 📄 PDF RAG AI (Retrieval-Augmented Generation)

## 🚀 Overview
This project is an AI-powered system that allows users to query PDF documents using natural language.

It uses Retrieval-Augmented Generation (RAG) to fetch relevant context from documents and generate accurate, grounded responses.

---

## 🧠 Architecture

PDF → Text Extraction → Chunking  
→ Embeddings → Vector DB (ChromaDB)  
→ Query → Retrieval → LLM → Answer  

---

## ⚙️ Features
- Semantic search using embeddings
- Context-aware responses (no hallucination)
- PDF ingestion and chunking
- Vector database (ChromaDB)
- Efficient retrieval pipeline

---

## 🛠️ Tech Stack
- Python
- ChromaDB
- Sentence Transformers / Embeddings
- OpenRouter (LLM)

---

## ▶️ Run

python3 main.py

---

## 💡 Example Queries

- What is this document about?
- Summarize key points
- What does the author say about X?

---

## 🧠 Key Learnings
- Building RAG pipelines
- Vector similarity search
- Embedding-based retrieval
- Chunking strategies
- Grounding LLM responses

---

## ⚡ Design Insight

The system retrieves relevant chunks before generating answers, reducing hallucinations and improving factual accuracy.

---

## 🚀 Future Improvements
- Multi-document support
- Better chunking strategies
- UI interface (Streamlit)
- Persistent vector storage

---

## 👨‍💻 Author
Divyansh Gupta