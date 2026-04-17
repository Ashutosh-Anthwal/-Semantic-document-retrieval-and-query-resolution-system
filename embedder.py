from sentence_transformers import SentenceTransformer
import numpy as np

# Upgraded model — much better at technical and academic content
model = SentenceTransformer("all-mpnet-base-v2")

def embed_chunks(chunks: list[dict]) -> np.ndarray:
    """Convert chunk texts into embedding vectors."""
    texts = [chunk["text"] for chunk in chunks]
    print(f"[Embedder] Embedding {len(texts)} chunks...")
    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        batch_size=32,
        normalize_embeddings=True   # normalized = cosine similarity works better
    )
    return embeddings

def embed_query(query: str) -> np.ndarray:
    """Convert a user question into an embedding vector."""
    return model.encode(
        [query],
        normalize_embeddings=True   # must match how chunks are embedded
    )[0]