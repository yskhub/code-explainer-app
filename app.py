import gradio as gr
import google.generativeai as genai
import os

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-pro")

def explain_code(code):
    if not code.strip():
        return "Please paste some Python code."

    prompt = f"""
You are a Python expert.

Explain the following Python code in SIMPLE language.

Provide:
1. What the code does (short paragraph)
2. Line-by-line explanation
3. 2–3 suggestions to improve the code

Python Code:
{code}
"""

    response = model.generate_content(prompt)
    return response.text

# Gradio UI
with gr.Blocks(title="🧠 Python Code Explainer") as app:
    gr.Markdown("# 🧠 Python Code Explainer App")
    gr.Markdown("Paste your Python code below and get a simple explanation.")

    code_input = gr.Code(language="python", label="Paste Python Code")
    output = gr.Markdown(label="Explanation")

    explain_btn = gr.Button("Explain Code")

    explain_btn.click(
        fn=explain_code,
        inputs=code_input,
        outputs=output
    )

app.launch()
