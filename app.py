import streamlit as st
import os
import time
import re
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# ---- AGENTS ----
from agents.manager_agent import manager_agent
from agents.report_agent import generate_report

# ---- RAG ----
from rag.ingest import load_documents, split_docs
from rag.vectorstore import create_vectorstore

# ---- LOAD ENV ----
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("❌ GROQ_API_KEY not found")
    st.stop()

# ---- LLM ----
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0
)

# ---- PAGE CONFIG ----
st.set_page_config(page_title="Enterprise AI Assistant", layout="wide")

# =====================================================
# 🌗 THEME TOGGLE
# =====================================================
theme = st.sidebar.toggle("🌗 Dark Mode", value=True)

if theme:
    # 🌙 DARK
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: white;
    }
    .user-box {
        background: linear-gradient(135deg, #00ffd5, #00bfa6);
        padding: 12px;
        border-radius: 15px;
        margin: 8px 0;
        color: black;
        font-weight: bold;
    }
    .ai-box {
        background: rgba(255,255,255,0.08);
        backdrop-filter: blur(10px);
        padding: 15px;
        border-radius: 15px;
        margin: 8px 0;
        border-left: 4px solid #00ffd5;
    }
    .highlight {
        color: #00ffd5;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

else:
    # ☀️ LIGHT
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #f5f7fa, #c3cfe2);
        color: black;
    }
    .user-box {
        background: #4facfe;
        padding: 12px;
        border-radius: 15px;
        margin: 8px 0;
        color: white;
        font-weight: bold;
    }
    .ai-box {
        background: #ffffff;
        padding: 15px;
        border-radius: 15px;
        margin: 8px 0;
        border-left: 4px solid #4facfe;
        color: black;
    }
    .highlight {
        color: #0077ff;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# ---- HEADER ----
st.markdown("<h2 style='text-align:center;'>🤖 Enterprise Multi-Agent AI System</h2>", unsafe_allow_html=True)

# ---- LOAD DATA ----
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data")

@st.cache_resource
def setup():
    docs = load_documents(DATA_PATH)
    docs = split_docs(docs)
    return create_vectorstore(docs)

db = setup()

# ---- SESSION ----
if "messages" not in st.session_state:
    st.session_state.messages = []

# =====================================================
# 🔥 KEYWORD HIGHLIGHT FUNCTION
# =====================================================
def highlight_keywords(text, query):
    words = query.lower().split()
    for word in words:
        text = re.sub(
            f"(?i)({word})",
            r'<span class="highlight">\1</span>',
            text
        )
    return text

# ---- INPUT ----
query = st.chat_input("💬 Ask your question...")

# ---- DISPLAY CHAT HISTORY ----
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f'<div class="user-box">👤 {msg["content"]}</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="ai-box">🤖 {msg["content"]}</div>',
            unsafe_allow_html=True
        )

# =====================================================
# 🚀 PROCESS QUERY
# =====================================================
if query:
    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.spinner("🤖 AI is typing..."):

        # Manager runs silently
        _ = manager_agent(llm, query)

        # 🔍 Retrieve relevant docs
        docs = db.similarity_search(query, k=2)
        context = "\n".join([d.page_content for d in docs])

        # 🧠 Generate answer
        answer = generate_report(llm, context, query)

        # ✨ Highlight keywords
        answer = highlight_keywords(answer, query)

        # ⌨️ Typing animation
        placeholder = st.empty()
        typed = ""

        for char in answer:
            typed += char
            placeholder.markdown(
                f'<div class="ai-box">🤖 {typed}</div>',
                unsafe_allow_html=True
            )
            time.sleep(0.005)

        # Save response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

# ---- CLEAR CHAT ----
if st.button("🧹 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# ---- FOOTER ----
st.markdown("---")
st.caption("🚀 Enterprise RAG Chat Assistant")