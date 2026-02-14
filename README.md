# 📚 DocuSense AI

An intelligent, interactive PDF study assistant powered by Google Gemini and FAISS. 

Upload any textbook, research paper, or document, and instantly ask questions to get context-aware, accurate answers. Designed to process large documents locally using HuggingFace embeddings and retrieve answers blazingly fast.

## 🚀 Features
* **Instant PDF Processing:** Extracts and chunks text dynamically.
* **Smart Retrieval (RAG):** Uses `FAISS` and `sentence-transformers` for highly accurate, local vector search.
* **Powered by Gemini:** Integrates Google's `Gemini 1.5 Flash` for intelligent and concise answer generation.
* **Hallucination Prevention:** Strictly bounded to answer *only* from the provided document context.

## 🛠️ Tech Stack
* **Frontend:** Streamlit
* **Framework:** LangChain
* **Embeddings:** HuggingFace (`all-MiniLM-L6-v2`)
* **Vector Database:** FAISS
* **LLM:** Google Gemini API

## 🏃‍♂️ Quick Start (Local Setup)
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file and add your Google API Key: `GOOGLE_API_KEY=your_key_here`
4. Run the app: `streamlit run studyBot.py`