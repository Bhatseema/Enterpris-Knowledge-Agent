from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

import os

# 🔥 FIX: load embeddings ONCE safely
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def create_vectorstore(docs):
    embeddings = get_embeddings()

    # 🔥 IMPORTANT: avoid empty docs crash
    if not docs:
        raise ValueError("❌ No documents found for vectorstore creation")

    db = FAISS.from_documents(docs, embeddings)
    return db