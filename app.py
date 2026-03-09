import gradio as gr
from dotenv import load_dotenv
from research_manager import ResearchManager

load_dotenv(override=True)


async def run(query: str, urls_text: str):
    urls = [line.strip() for line in urls_text.splitlines() if line.strip()] if urls_text else []
    async for chunk in ResearchManager().run(query, urls=urls):
        yield chunk


with gr.Blocks(theme=gr.themes.Default(primary_hue="sky")) as ui:
    gr.Markdown("# Deep Research")
    query_textbox = gr.Textbox(label="What topic would you like to research?")
    urls_textbox = gr.Textbox(
        label="Optional URLs to include (one per line)",
        lines=3,
        placeholder="https://example.com/article-1\nhttps://example.com/blog-post",
    )
    run_button = gr.Button("Run", variant="primary")
    report = gr.Markdown(label="Report")
    run_button.click(fn=run, inputs=[query_textbox, urls_textbox], outputs=report)
    query_textbox.submit(fn=run, inputs=[query_textbox, urls_textbox], outputs=report)
    urls_textbox.submit(fn=run, inputs=[query_textbox, urls_textbox], outputs=report)

ui.launch(inbrowser=True)
