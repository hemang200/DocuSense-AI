from dotenv import load_dotenv
import os

import streamlit as st
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()
# api_key = os.getenv("API_KEY")
api_key = os.environ.get("API_KEY")

st.header("📚 studyBot - Ask Questions from Your PDF")

with st.sidebar:
    st.title("📘 Upload PDF")
    file = st.file_uploader("Upload your PDF file here", type="pdf")

if file is not None:
    # 1. Extract text
    pdf = PdfReader(file)
    text = ""
    for page in pdf.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted

    if not text.strip():
        st.warning("No readable text found in this PDF.")
        st.stop()

    # 2. Split text
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_text(text)

    # 3. Create Embeddings & Vector Store
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vector_store = FAISS.from_texts(chunks, embeddings)

    # 4. User Question
    user_query = st.text_input("💬 Type your question here")

    if user_query:
        # Search for relevant chunks
        matching_docs = vector_store.similarity_search(user_query)

        # Manually join the context (This replaces load_qa_chain)
        context_text = "\n\n".join([doc.page_content for doc in matching_docs])

        # Define LLM
        llm = ChatGoogleGenerativeAI(
            model="gemini-flash-latest",
            google_api_key=api_key,
            temperature=0.3
        )

        # Create the Prompt Manually
        prompt = f"""
        You are a helpful study assistant.
        Answer the question using ONLY the provided context below.

        Context:
        {context_text}

        Question:
        {user_query}
        """

        with st.spinner("Thinking..."):
            # Run the LLM directly
            response = llm.invoke(prompt)

            st.subheader("📖 Answer")
            # ✅ FIXED: Use .content instead of .text
            st.write(response.text)

# streamlit run studyBot.py