from src.pdf_processor import extract_text_from_pdf
from src.chunker import chunk_pages
from src.embedder import embed_chunks, embed_query
from src.vector_store import VectorStore
from src.llm import answer_from_context, clear_history  # ← add clear_history here

store = VectorStore()
all_chunks = []

def load_pdf(pdf_path: str) -> str:

    print(f"[RAG] Loading PDF: {pdf_path}")

    store.clear()
    clear_history()  # ← add this line

    pages = extract_text_from_pdf(pdf_path)

    if not pages:
        return "❌ Could not extract text from this PDF."

    all_chunks = chunk_pages(pages)
    embeddings = embed_chunks(all_chunks)
    store.build(all_chunks, embeddings)

    return f"✅ PDF loaded! {len(pages)} pages → {len(all_chunks)} chunks indexed. Ready for questions!"

def ask_question(question: str) -> tuple[str, str]:
    if store.index is None:
        return "⚠️ Please upload a PDF first.", ""

    if not question.strip():
        return "⚠️ Please type a question.", ""

    query_vec = embed_query(question)
    top_chunks = store.search(query_vec, top_k=4)
    answer = answer_from_context(question, top_chunks)

    sources = ""
    for i, chunk in enumerate(top_chunks):
        sources += f"📄 Source {i+1} — Page {chunk['page_num']} (relevance: {chunk['score']})\n"
        sources += f"{chunk['text'][:400]}...\n\n"
        sources += "─" * 60 + "\n\n"

    return answer, sources