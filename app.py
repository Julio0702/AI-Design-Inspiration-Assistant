import os
import gradio as gr
from PIL import Image
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# ----------------- CONFIGURATION -----------------
# Load environment variables from .env file
load_dotenv()

# Retrieve the Hugging Face Token from system environment
HF_TOKEN = os.getenv("HF_TOKEN")

# Initialize the Inference Client with the SDXL model
# We use stabilityai/stable-diffusion-xl-base-1.0 for high-quality designs
client = InferenceClient(
    model="stabilityai/stable-diffusion-xl-base-1.0",
    token=HF_TOKEN
)
# --------------------------------------------------

def generate_design(category, material, style, specific_details):
    """
    Core logic to generate design sketches based on user input.
    Constructs a professional prompt for the AI model.
    """
    prompt = (f"Professional product design photo, {category}, made of luxury {material}, "
              f"{style} style, {specific_details}, studio lighting, high resolution, "
              f"8k, isolated on white background, highly detailed")
    
    try:
        # Call the Hugging Face Inference API via the SDK
        image = client.text_to_image(prompt)
        return image
            
    except Exception as e:
        # Handle the 'Model Loading' state (HTTP 503)
        if "503" in str(e) or "loading" in str(e).lower():
            raise gr.Error("AI model is warming up (503). Please wait 20 seconds and retry.")
        else:
            raise gr.Error(f"Generation Error: {str(e)}")

# ----------------- GRADIO INTERFACE -----------------
# Creating a clean, modern UI using the 'Soft' theme
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# ✨ Spark: AI Design Inspiration Assistant")
    gr.Markdown("An AI-powered tool for jewelry and fashion designers to visualize creative concepts.")
    
    with gr.Row():
        # Input Section
        with gr.Column(scale=1):
            category = gr.Dropdown(
                choices=["Ring", "Necklace", "Earrings", "Watch", "Dress", "Handbag"], 
                label="Product Category", 
                value="Necklace"
            )
            material = gr.Dropdown(
                choices=["18k Gold", "Platinum", "Rose Gold", "Sterling Silver", "Silk", "Leather"], 
                label="Primary Material", 
                value="18k Gold"
            )
            style = gr.Dropdown(
                choices=["Minimalist", "Vintage Art Deco", "Futuristic", "Floral/Nature", "Geometric"], 
                label="Design Style", 
                value="Minimalist"
            )
            specific_details = gr.Textbox(
                label="Specific Details", 
                placeholder="e.g., heart shape, inlaid with emerald, matte finish..."
            )
            submit_btn = gr.Button("🔥 Generate Design", variant="primary")
        
        # Output Section
        with gr.Column(scale=2):
            output_image = gr.Image(label="Generated Design Sketch")

    # Link the button click to the generation function
    submit_btn.click(
        fn=generate_design, 
        inputs=[category, material, style, specific_details], 
        outputs=output_image
    )

if __name__ == "__main__":
    # Launch the web application locally
    demo.launch()