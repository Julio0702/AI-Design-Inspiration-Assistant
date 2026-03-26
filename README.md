Spark is a generative AI tool designed to bridge the gap between creative intuition and digital visualization for jewelry and fashion designers. This project demonstrates the integration of Generative AI (Stable Diffusion XL) with a modern Python backend and a responsive Gradio web interface.

🚀 Key Features
Text-to-Sketch: Generate high-fidelity luxury product concepts (Rings, Necklaces, Watches, etc.).

Professional Prompt Engineering: Optimized to handle materials like 18k Gold, Platinum, and Silk with studio-quality lighting.

Secure Configuration: Implements Environment Variables to protect API credentials.

Resilient Inference: Custom error handling for Model Cold Starts (HTTP 503) and API routing.

🛠️ Tech Stack
Language: Python 3.10+

Frontend: Gradio

AI Engine: Hugging Face Inference API (Model: SDXL 1.0)

Environment Management: python-dotenv

## 📦 Installation & Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file and add your `HF_TOKEN`.
4. Run the app: `python app.py`
