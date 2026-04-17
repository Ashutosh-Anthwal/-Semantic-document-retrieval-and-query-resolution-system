# 📚 Doubt Finder

A local RAG (Retrieval-Augmented Generation) app that lets you upload any PDF — notes, textbooks, research papers — and ask questions about it in natural language. Answers are grounded strictly in the document, with source references included.

---

## 🧠 How It Works

```
PDF Upload → Text Extraction → Sentence-aware Chunking
    → Embedding (all-mpnet-base-v2) → FAISS Vector Index
        → Query Embedding → Similarity Search → Mistral (via Ollama) → Answer
```

1. **PDF Processor** — Extracts clean text page-by-page using PyMuPDF
2. **Chunker** — Splits text into overlapping, sentence-boundary-respecting chunks (300 words, 50-word overlap)
3. **Embedder** — Encodes chunks and queries using `all-mpnet-base-v2` with cosine-normalized vectors
4. **Vector Store** — Indexes embeddings in FAISS (`IndexFlatIP`) for exact similarity search
5. **LLM** — Sends retrieved context + question to a local Mistral model via Ollama, with full conversation memory
6. **Interface** — Gradio web UI for uploading PDFs and asking questions

---

## 🗂 Project Structure

```
doubt-finder/
├── interface.py        # Gradio UI — entry point
├── rag.py              # Orchestrates the full RAG pipeline
├── pdf_processor.py    # PDF text extraction (PyMuPDF)
├── chunker.py          # Sentence-aware text chunking with overlap
├── embedder.py         # Sentence embedding (sentence-transformers)
├── vector_store.py     # FAISS vector index (build + search)
├── llm.py              # Ollama/Mistral integration + conversation memory
├── requirements.txt    # Python dependencies
└── .gitignore
```

---

## ⚙️ Prerequisites

### 1. Python
Python **3.10+** is required.

### 2. Ollama + Mistral
This app uses a **local LLM** via [Ollama](https://ollama.com). Install it and pull the Mistral model:

```bash
# Install Ollama (macOS/Linux)
curl -fsSL https://ollama.com/install.sh | sh

# Pull the Mistral model
ollama pull mistral

# Start the Ollama server (runs on http://localhost:11434)
ollama serve
```

> On macOS, Ollama runs as a background service automatically after installation.

---

## 🚀 Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/doubt-finder.git
cd doubt-finder

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

> **Note:** `sentence-transformers` will download the `all-mpnet-base-v2` model (~420 MB) on first run. This is cached locally for subsequent runs.

---

## ▶️ Running the App

Make sure Ollama is running, then:

```bash
python interface.py
```

Open your browser at **http://localhost:7860** (Gradio will print the URL).

---

## 💡 Usage

1. **Upload a PDF** using the file picker on the left
2. Click **Load PDF** — wait for the status message confirming chunks are indexed
3. **Type your question** in the text box on the right
4. Click **Find Answer**
5. View the **Answer** and the **Source Chunks** (page number + relevance score) that grounded it

Conversation memory is active — you can ask follow-up questions naturally. Memory and the index are both cleared when you upload a new PDF.

---

## 🔧 Configuration

Key parameters you can tune directly in the source files:

| Parameter | File | Default | Description |
|---|---|---|---|
| `chunk_size` | `chunker.py` | `300` | Max words per chunk |
| `overlap` | `chunker.py` | `50` | Word overlap between chunks |
| `top_k` | `rag.py` | `4` | Number of chunks retrieved per query |
| `MODEL` | `llm.py` | `"mistral"` | Ollama model name |
| `batch_size` | `embedder.py` | `32` | Embedding batch size |

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `pymupdf` | PDF text extraction |
| `sentence-transformers` | Text embedding (`all-mpnet-base-v2`) |
| `faiss-cpu` | Vector similarity search |
| `gradio` | Web UI |
| `requests` | HTTP calls to Ollama API |
| `numpy` | Numerical operations |

---

## 🐛 Troubleshooting

**`Connection refused` on ask:**
Ollama isn't running. Start it with `ollama serve`.

**`Model not found` error:**
Run `ollama pull mistral` to download the model first.

**Slow first run:**
The `all-mpnet-base-v2` embedding model is being downloaded (~420 MB). This only happens once.

**Poor answer quality:**
Try increasing `top_k` in `rag.py` (e.g. `6`) or reducing `chunk_size` in `chunker.py` (e.g. `200`) for denser retrieval.

**Scanned PDF returns no text:**
PyMuPDF only extracts digital text. Scanned PDFs require OCR preprocessing (e.g. `pytesseract` or `ocrmypdf`) before use.

---

## 📄 License

MIT License. See `LICENSE` for details.