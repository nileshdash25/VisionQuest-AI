import gradio as gr
import google.generativeai as genai
import os
from dotenv import load_dotenv

# 1. Secure API Key Loading
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("🚨 GEMINI_API_KEY is missing! Check your .env file.")

genai.configure(api_key=api_key)

# 🔥 7-Model Fallback List (Vision Supported Models)
GEMINI_MODELS = [
    'gemini-2.5-flash',
    'gemini-2.0-flash',
    'gemini-1.5-flash-latest',
    'gemini-1.5-flash',
    'gemini-1.5-pro-latest',
    'gemini-1.5-pro',
    'gemini-pro-vision'
]

# 2. Main AI Function (Looping Architecture)
def analyze_image(image, user_prompt):
    if image is None:
        return "⚠️ Please upload an image first!"
    if not user_prompt:
        user_prompt = "Analyze this image and describe what you see in detail."

    last_error = ""
    
    # Loop through all 7 models one by one
    for model_name in GEMINI_MODELS:
        try:
            print(f"Trying model: {model_name}...")
            # Model set karna
            model = genai.GenerativeModel(model_name)
            
            # Request bhejna
            response = model.generate_content([user_prompt, image])
            
            # Agar success hua, toh yahi se return kar do aur loop tod do
            return f"🟢 [Success! Powered by {model_name}]\n\n{response.text}"
            
        except Exception as e:
            # Agar error aaya, toh console mein print karo aur agla model try karo
            print(f"❌ {model_name} failed: {str(e)}")
            last_error = str(e)
            continue 
    
    # Agar saare 7 models fail ho gaye
    return f"🚨 System Failure: Saare 7 Gemini models fail ho gaye (Quota Exhausted ya API down hai).\n\nLast Error: {last_error}"

# 3. Gradio UI Design
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 👁️ VisionQuest AI")
    gr.Markdown("Upload any image. Built with an Unbreakable **7-Model Gemini Fallback Loop**.")

    with gr.Row():
        with gr.Column():
            img_input = gr.Image(type="pil", label="Upload Image")
            text_input = gr.Textbox(label="Your Question", placeholder="E.g., What is the answer to the question in this image?")
            submit_btn = gr.Button("Analyze 🚀", variant="primary")

        with gr.Column():
            text_output = gr.Textbox(label="AI Analysis Result", lines=12)

    submit_btn.click(fn=analyze_image, inputs=[img_input, text_input], outputs=text_output)

# 4. Run App
if __name__ == "__main__":
    demo.launch()