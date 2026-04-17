import fitz

def extract_text_from_pdf(pdf_path: str) -> list[dict]:
    """
    Extracts text page by page from a PDF.
    Returns a list of dicts: {page_num, text}
    """
    doc = fitz.open(pdf_path)
    pages = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text("text")

        # Clean up the text
        text = text.strip()
        text = "\n".join(
            line.strip() for line in text.splitlines()
            if line.strip()  # remove blank lines
        )

        if text:  # only add pages that have content
            pages.append({
                "page_num": page_num + 1,
                "text": text
            })

    doc.close()
    return pages