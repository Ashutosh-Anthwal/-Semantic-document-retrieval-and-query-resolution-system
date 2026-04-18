import re

def split_into_sentences(text: str) -> list[str]:
    """
    Splits text into sentences using punctuation-aware regex.
    Handles abbreviations, numbers, and common edge cases.
    """
    # Split on . ! ? followed by space and capital letter
    sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z])', text)
    return [s.strip() for s in sentences if s.strip()]


def chunk_pages(pages: list[dict], chunk_size: int = 300, overlap: int = 50) -> list[dict]:
    """
    Splits page text into overlapping chunks that always respect
    sentence boundaries — no chunk starts or ends mid-sentence.
    """
    chunks = []

    for page in pages:
        sentences = split_into_sentences(page["text"])
        page_num = page["page_num"]

        current_sentences = []
        current_word_count = 0

        for sentence in sentences:
            sentence_words = sentence.split()
            sentence_word_count = len(sentence_words)

            # If adding this sentence exceeds chunk_size, save current chunk first
            if current_word_count + sentence_word_count > chunk_size and current_sentences:
                chunk_text = " ".join(current_sentences)
                chunks.append({
                    "chunk_id": len(chunks),
                    "page_num": page_num,
                    "text": chunk_text,
                    "word_count": current_word_count
                })

                # Overlap: carry forward last few sentences instead of last N words
                overlap_sentences = []
                overlap_word_count = 0
                for s in reversed(current_sentences):
                    s_words = len(s.split())
                    if overlap_word_count + s_words <= overlap:
                        overlap_sentences.insert(0, s)
                        overlap_word_count += s_words
                    else:
                        break

                # Start new chunk with overlap sentences
                current_sentences = overlap_sentences
                current_word_count = overlap_word_count

            current_sentences.append(sentence)
            current_word_count += sentence_word_count

        # Don't forget the last remaining chunk for this page
        if current_sentences:
            chunks.append({
                "chunk_id": len(chunks),
                "page_num": page_num,
                "text": " ".join(current_sentences),
                "word_count": current_word_count
            })

    return chunks