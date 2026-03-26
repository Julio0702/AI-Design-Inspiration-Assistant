import gradio as gr
from huggingface_hub import InferenceClient
from PIL import Image

# ----------------- CONFIGURATION -----------------
HF_TOKEN = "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" 

# 使用 SDK 自动管理模型连接
client = InferenceClient(
    model="stabilityai/stable-diffusion-xl-base-1.0",
    token=HF_TOKEN
)
# --------------------------------------------------

def generate_design(category, material, style, specific_details):
    prompt = (f"Professional product design photo, {category}, made of luxury {material}, "
              f"{style} style, {specific_details}, studio lighting, high resolution, "
              f"8k, isolated on white background, highly detailed")
    
    try:
        # 直接调用 SDK 推理
        image = client.text_to_image(prompt)
        return image
            
    except Exception as e:
        # 捕捉“模型正在加载”的 503 状态
        if "503" in str(e) or "loading" in str(e).lower():
            raise gr.Error("AI is warming up (503)! Please wait 20 seconds and click Generate again.")
        else:
            raise gr.Error(f"Error: {str(e)}")

# 构建界面
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# ✨ Spark: AI Design Inspiration Assistant")
    
    with gr.Row():
        with gr.Column(scale=1):
            category = gr.Dropdown(choices=["Ring", "Necklace", "Earrings", "Watch", "Dress"], label="Product Category", value="Necklace")
            material = gr.Dropdown(choices=["18k Gold", "Platinum", "Rose Gold", "Sterling Silver", "Silk"], label="Primary Material", value="18k Gold")
            style = gr.Dropdown(choices=["Minimalist", "Vintage Art Deco", "Futuristic", "Geometric"], label="Design Style", value="Minimalist")
            specific_details = gr.Textbox(label="Specific Details", placeholder="e.g., heart shape, inlaid with emerald...")
            submit_btn = gr.Button("🔥 Generate Design", variant="primary")
        
        with gr.Column(scale=2):
            output_image = gr.Image(label="Generated Sketch")

    submit_btn.click(fn=generate_design, inputs=[category, material, style, specific_details], outputs=output_image)

if __name__ == "__main__":
    demo.launch()