# 👁️ VisionQuest AI

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Gradio](https://img.shields.io/badge/Gradio-UI-orange.svg)
![Gemini](https://img.shields.io/badge/Google%20Gemini-Multimodal-yellow.svg)

**VisionQuest AI** is a robust, multimodal Artificial Intelligence application that gives "eyes" to LLMs. Users can upload any image (diagrams, handwritten notes, medical scans, etc.) along with a text prompt, and the AI will analyze and extract detailed information from the visual data.

Developed by **Nilesh Dash**.

## 🚀 Key Features

* **Multimodal Analysis:** Combines image processing with advanced Natural Language Processing.
* **Unbreakable Fallback Architecture:** Features a custom **7-Model Fallback Loop**. If the primary Gemini model fails (due to API rate limits, 429 quota exhausted, or 404 errors), the system silently and automatically cascades through a list of 6 backup Gemini models until it successfully fetches a response.
* **Interactive UI:** Built with Gradio for a seamless, rapid, and user-friendly web interface.
* **Secure Setup:** Utilizes `python-dotenv` to ensure API keys remain completely secure and isolated from the codebase.

## 🧠 The 7-Model Fallback Sequence
To ensure high availability and bypass free-tier API rate limits, the app sequences through the following models:
1. `gemini-2.5-flash`
2. `gemini-2.0-flash`
3. `gemini-1.5-flash-latest`
4. `gemini-1.5-flash`
5. `gemini-1.5-pro-latest`
6. `gemini-1.5-pro`
7. `gemini-pro-vision`

## 🛠️ Tech Stack

* **Language:** Python
* **Frontend UI:** Gradio
* **AI Provider:** Google Generative AI (Gemini SDK)
* **Image Processing:** Pillow (PIL)
* **Environment Management:** python-dotenv

## 💻 Local Installation & Setup

Follow these steps to run the project locally on your machine:

**1. Clone the repository:**
```bash
git clone [https://github.com/nileshdash25/VisionQuest-AI.git](https://github.com/nileshdash25/VisionQuest-AI.git)
cd VisionQuest-AI
