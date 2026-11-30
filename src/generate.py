import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.8-flash")


def generate_answer(question, context):

    prompt = f"""
You are a Government Scheme Assistant.

Answer the user's question using ONLY the context provided below.

If the answer is not available in the context, clearly say:
"I could not find this information in the available documents."

Do not make up information.

Context:
{context}

Question:
{question}

Answer:
"""

    response = model.generate_content(prompt)

    return response.text