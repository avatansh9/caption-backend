import gradio as gr
from PIL import Image
from model_loader import load_model
from caption_generator import generate_captions

processor, model = load_model()

def run_caption(image, tone):
    captions = generate_captions(image, processor, model, tone)
    return "\n\n".join(captions)

demo = gr.Interface(
    fn=run_caption,
    inputs=[
        gr.Image(type="pil"),
        gr.Dropdown(["casual", "professional", "promotional", "friendly", "informative"], value="casual")
    ],
    outputs="text",
    title="Caption Pro 🚀",
    description="Upload an image and generate AI captions."
)

demo.launch()
