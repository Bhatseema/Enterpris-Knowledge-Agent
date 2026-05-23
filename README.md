
---

# Enterprise Multi-Agent AI Assistant

```md
# Enterprise Multi-Agent AI Assistant

A Multi-Agent AI system using Retrieval-Augmented Generation (RAG) to provide accurate document-based answers in enterprise environments.

## Features
- Multi-Agent Architecture
- Document-based Q&A
- FAISS Vector Search
- PDF, DOCX, TXT, CSV Support
- Streamlit Interactive UI
- Dark/Light Mode
- Chat History

## Agents Used
- Manager Agent
- Retrieval Agent
- Report Agent
- SQL Agent

## Tech Stack
- Python
- Streamlit
- LangChain
- Groq API
- FAISS
- HuggingFace Embeddings

## Workflow
1. Load documents
2. Split into chunks
3. Create embeddings
4. Store in FAISS
5. Manager agent routes query
6. Retrieve relevant context
7. Generate final response

## Installation

```bash
pip install -r requirements.txt
Run Application
streamlit run app.py
Advantages
Reduced hallucination
Scalable architecture
Faster document retrieval
Accurate AI responses
Future Enhancements
Real SQL Agent
Cloud Deployment
Authentication
Voice Interaction
Author

Seema Bhat
