import gradio as gr
import sys
import os
from pathlib import Path

# Path setup
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR / "src"))

from assistant import ask_assistant

# AI se answer lene ka function
def chat_interface(question, history):
    if not question.strip():
        return "Please ask a question."
    try:
        answer = ask_assistant(question)
        return answer
    except Exception as e:
        return f"Error: {e}"

# Ek professional 'Ocean' (Blue/White) theme
custom_theme = gr.themes.Soft(
    primary_hue="blue",
    secondary_hue="slate",
    neutral_hue="slate",
).set(
    body_background_fill="#f4f6f8",  # Light grey background
    block_background_fill="#ffffff", # White chat boxes
    block_shadow="*shadow_drop_lg"   # Halki si shadow
)

# Custom CSS (Design tweaks)
custom_css = """
.gradio-container { font-family: 'Inter', sans-serif; }
#title-header { text-align: center; margin-bottom: 20px; }
#title-header h1 { color: #1e3a8a; font-weight: 800; }
#title-header p { color: #475569; font-size: 1.1em; }
"""

# Blocks banaiye (bina theme aur css ke)
with gr.Blocks() as demo:
    
    # Header Section
    with gr.Row(elem_id="title-header"):
        with gr.Column():
            gr.Markdown(
                """
                # 📊 AI Business Intelligence Copilot
                **Ask questions about sales, top products, or countries. Powered by Gemini & MySQL.**
                """
            )
    
    # Chat Section
    gr.ChatInterface(
        fn=chat_interface,
        
        examples=[
            "What were the top 3 products?",
            "Which country has the highest sales?",
            "How many total customers do we have?"
        ],
      
        chatbot=gr.Chatbot(height=500)
    )

if __name__ == "__main__":
    # Ab theme aur css launch() mein jayenge
    demo.launch(theme=custom_theme, css=custom_css)

