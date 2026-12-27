import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()


class GeminiService:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Gemini API key is missing from .env")

        self.client = genai.Client(api_key=api_key)
        self.model_name = "gemini-3.5-flash-lite"

    def generate_answer(self, question, context):
        if not context:
            return "No relevant information was found in the documents."

        prompt = f"""
You are an AI Document Intelligence Assistant.

Answer the user's question using ONLY the document context below.

Rules:
1. Do not use outside knowledge.
2. If the answer is unavailable, say so.
3. Keep the answer clear and easy to understand.
4. Mention source page numbers when possible.
5. Never invent information.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

        for attempt in range(3):
            try:
                response = self.client.interactions.create(
                    model=self.model_name,
                    input=prompt
                )

                return response.output_text

            except Exception as error:
                print(f"Gemini request failed: {error}")

                if attempt == 2:
                    raise

                print("Retrying...")
                time.sleep(2 ** (attempt + 1))