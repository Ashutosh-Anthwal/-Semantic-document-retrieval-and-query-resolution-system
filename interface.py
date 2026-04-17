import gradio as gr
from rag import load_pdf, ask_question

def handle_upload(pdf_file):
    if pdf_file is None:
        return "⚠️ No file uploaded."
    try:
        filepath = pdf_file if isinstance(pdf_file, str) else pdf_file.name
        return load_pdf(filepath)
    except Exception as e:
        return f"❌ Error loading PDF: {str(e)}"

def handle_question(question):
    try:
        answer, sources = ask_question(question)
        return answer, sources
    except Exception as e:
        return f"❌ Error: {str(e)}", ""

with gr.Blocks(title="📚 Doubt Finder", theme=gr.themes.Soft()) as app:
    gr.Markdown("# 📚 Doubt Finder")
    gr.Markdown("Upload your notes or textbook PDF, then ask any question about it.")

    with gr.Row():
        with gr.Column(scale=1):
            pdf_input = gr.File(label="📄 Upload PDF", file_types=[".pdf"])
            upload_btn = gr.Button("📥 Load PDF", variant="primary")
            upload_status = gr.Textbox(label="Status", interactive=False)

        with gr.Column(scale=2):
            question_input = gr.Textbox(
                label="❓ Your Question",
                placeholder="e.g. What is KNN? How does backpropagation work?",
                lines=2
            )
            ask_btn = gr.Button("🔍 Find Answer", variant="primary")
            answer_output = gr.Textbox(label="💡 Answer", lines=4, interactive=False)
            sources_output = gr.Textbox(label="📖 Source Chunks", lines=12, interactive=False)

    upload_btn.click(fn=handle_upload, inputs=pdf_input, outputs=upload_status)
    ask_btn.click(fn=handle_question, inputs=question_input, outputs=[answer_output, sources_output])

if __name__ == "__main__":
    app.launch()