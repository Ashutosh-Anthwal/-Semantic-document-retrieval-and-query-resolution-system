import faiss
import numpy as np

class VectorStore:
    def __init__(self):
        self.index = None
        self.chunks = []

    def clear(self):
        """Reset the index and chunks."""
        self.index = None
        self.chunks = []

    def build(self, chunks: list[dict], embeddings: np.ndarray):
        """Build FAISS index from embeddings."""
        self.chunks = chunks
        dimension = embeddings.shape[1]

        embeddings = embeddings.astype("float32")  # ← add this line
        faiss.normalize_L2(embeddings)

        # Normalize for cosine similarity
        faiss.normalize_L2(embeddings)

        # Build flat index (exact search — perfect for your use case)
        self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings)
        print(f"[VectorStore] Indexed {len(chunks)} chunks.")

    def search(self, query_embedding: np.ndarray, top_k: int = 4) -> list[dict]:
        """Find top_k most relevant chunks for a query."""
        query_embedding = query_embedding.reshape(1, -1).astype("float32")
        faiss.normalize_L2(query_embedding)

        scores, indices = self.index.search(query_embedding, top_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:
                continue
            chunk = self.chunks[idx].copy()
            chunk["score"] = round(float(score), 4)
            results.append(chunk)

        return results