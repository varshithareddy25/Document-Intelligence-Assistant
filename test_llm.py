
from backend.services.llm_service import GeminiService

# Create Gemini service
gemini = GeminiService()

# Sample document context
context = """
Page 1: Artificial intelligence is the ability of
machines to perform tasks that normally require
human intelligence.

Page 2: Machine learning is a branch of artificial
intelligence that allows computers to learn from data.
"""

# Ask a question
question = "What is artificial intelligence?"

print("Sending question to Gemini...")

answer = gemini.generate_answer(question, context)

print("\nQuestion:", question)
print("\nGemini Answer:")
print(answer)

print("\nGemini integration test completed!")

