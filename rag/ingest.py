from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader
)
from langchain_core.documents import Document
import pandas as pd
import os

# ⭐ ADD CHUNKING SUPPORT
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_documents(folder_path):
    docs = []

    if not os.path.exists(folder_path):
        raise FileNotFoundError(f"❌ Folder not found: {folder_path}")

    for file in os.listdir(folder_path):
        path = os.path.join(folder_path, file)

        if file.endswith(".pdf"):
            loader = PyPDFLoader(path)
            for doc in loader.load():
                doc.metadata["source"] = file
                docs.append(doc)

        elif file.endswith(".docx"):
            loader = Docx2txtLoader(path)
            for doc in loader.load():
                doc.metadata["source"] = file
                docs.append(doc)

        elif file.endswith(".txt"):
            loader = TextLoader(path, encoding="utf-8")
            for doc in loader.load():
                doc.metadata["source"] = file
                docs.append(doc)

        elif file.endswith(".csv"):
            df = pd.read_csv(path)

            for _, row in df.iterrows():
                text = " | ".join(str(v) for v in row.values)
                docs.append(
                    Document(
                        page_content=text,
                        metadata={"source": file}
                    )
                )

    return docs


# ⭐ CHUNKING FUNCTION (VERY IMPORTANT)
def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    return splitter.split_documents(docs)