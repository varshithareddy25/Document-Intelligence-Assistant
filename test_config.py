import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read configuration
embedding_model = os.getenv("EMBEDDING_MODEL")
chroma_path = os.getenv("CHROMA_DB_PATH")
database_url = os.getenv("DATABASE_URL")

print("Checking project configuration...\n")

print("Embedding Model:", embedding_model)
print("Chroma Database Path:", chroma_path)
print("Database URL:", database_url)

# Check API key without displaying it
api_key = os.getenv("GEMINI_API_KEY")

if api_key and api_key != "your_gemini_api_key_here":
    print("Gemini API Key: Configured")
else:
    print("Gemini API Key: Not configured yet")

print("\nConfiguration check completed!")