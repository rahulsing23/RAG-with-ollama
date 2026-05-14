# RAG Application with Ollama + Llama 3.2

A simple Retrieval-Augmented Generation (RAG) pipeline using:

- Ollama
- Llama 3.2
- LangChain
- ChromaDB
- HuggingFace Embeddings

This project loads documents, splits them into chunks, stores embeddings in a vector database, and answers questions using a local open-source LLM.

---

# Architecture

```text
Documents
   ↓
Text Cleaning
   ↓
Chunking
   ↓
Embeddings
   ↓
Vector Database (Chroma)
   ↓
Retriever
   ↓
Llama 3.2 (Ollama)
   ↓
Final Answer
```

---

# Features

- Fully local RAG pipeline
- Open-source LLM using Ollama
- PDF/Text document support
- Vector search with ChromaDB
- Semantic retrieval
- No OpenAI API required

---

# Tech Stack

- Python
- LangChain
- Ollama
- ChromaDB
- HuggingFace Embeddings
- Llama 3.2

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/rahulsing23/RAG-with-ollama.git

```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -U langchain
pip install -U langchain-community
pip install -U langchain-text-splitters
pip install -U langchain-huggingface
pip install -U chromadb
pip install -U pypdf
pip install -U sentence-transformers
pip install -U openai
```

---

# Install Ollama

Download Ollama:

https://ollama.com/download

---

# Pull Llama 3.2 Model

```bash
ollama pull llama3.2
```

Verify installation:

```bash
ollama list
```

Start Ollama server:

```bash
ollama serve
```

---

# Example

```text
Ask Question:
How is Deep Learning suitable for Big Data Analysis?

Answer:
Here are the bullet points explaining how Deep Learning is suitable for Big Data Analysis:

• It doesn't need labeled data for training the network, making it useful for large datasets with limited or no annotated information.

• It provides good results in solving complex and high-dimensional machine learning problems, including dimensionality reduction, feature selection, feature extraction, classification, and clustering.

• Deep Learning algorithms use a huge amount of unsupervised data to automatically extract complex representations.

• Big Data refers to data that exceeds the typical storage capacity of conventional databases and analysis techniques, which deep learning can handle efficiently.

• The hierarchical multi-level learning approach used in Deep Learning extracts meaningful representations of raw data, making it suitable for big data.
```

---

# Recommended Chunk Settings

| Use Case | Chunk Size | Overlap |
|---|---|---|
| PDFs | 800 | 150 |
| Research Papers | 1000 | 200 |
| Code | 600 | 100 |
| Documentation | 700 | 120 |

---

# Recommended Embedding Models

| Model | Speed | Quality |
|---|---|---|
| all-MiniLM-L6-v2 | Fast | Good |
| bge-base-en-v1.5 | Medium | Better |
| e5-large-v2 | Slow | Excellent |

---

# Future Improvements

- Conversational memory
- Hybrid search
- Reranking
- Streaming responses
- Multi-PDF support
- Web UI with Streamlit
- Agentic RAG

---

# Useful Commands

## List Ollama Models

```bash
ollama list
```

## Remove Model

```bash
ollama rm llama3.2
```

## Run Model Directly

```bash
ollama run llama3.2
```

---

# References

- https://ollama.com
- https://python.langchain.com
- https://www.trychroma.com

---

# License

MIT License
