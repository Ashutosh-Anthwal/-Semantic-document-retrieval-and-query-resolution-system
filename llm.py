import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "mistral"

# Conversation memory — stores full chat history while app is running
conversation_history = []

def classify_question_complexity(question: str) -> str:
    """
    Uses Ollama to intelligently classify whether a question
    needs a short or detailed answer.
    """
    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "messages": [{
            "role": "user",
            "content": f"""Classify this question as either 'simple' or 'detailed'.
'simple' = factual, one-line answer is enough.
'detailed' = requires explanation, context, or depth.
Reply with only one word: simple or detailed. No punctuation.

Question: {question}"""
        }],
        "stream": False,
        "options": {
            "num_predict": 5,
            "temperature": 0.0
        }
    })

    result = response.json()["message"]["content"].strip().lower()
    return "detailed" if "detailed" in result else "simple"


def answer_from_context(question: str, context_chunks: list[dict]) -> str:
    """Generate a grounded answer using retrieved chunks, with conversation memory."""
    global conversation_history

    context = "\n\n".join([
        f"[Page {c['page_num']}]: {c['text']}"
        for c in context_chunks
    ])

    complexity = classify_question_complexity(question)

    if complexity == "simple":
        instruction = "Answer in 1-2 sentences. Be direct and concise."
        num_predict = 120
    else:
        instruction = (
            "Give a thorough, well-structured answer. "
            "Use all relevant details from the context. "
            "Explain clearly as if teaching a student. "
            "Use multiple sentences or paragraphs if needed."
        )
        num_predict = 512

    # System message sets the assistant's behavior
    system_message = {
        "role": "system",
        "content": f"""You are a study assistant. Answer questions strictly based on the context below.
If the answer is not in the context, say "I couldn't find that in the document."
{instruction}

Context:
{context}"""
    }

    # Add the new user question to history
    conversation_history.append({
        "role": "user",
        "content": question
    })

    # Build full message list: system + entire history
    messages = [system_message] + conversation_history

    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "options": {
            "num_predict": num_predict,
            "temperature": 0.2
        }
    })

    assistant_reply = response.json()["message"]["content"].strip()

    # Save assistant reply into history so next question knows about it
    conversation_history.append({
        "role": "assistant",
        "content": assistant_reply
    })

    return assistant_reply


def clear_history():
    conversation_history.clear()
    print("[LLM] Conversation history cleared.")