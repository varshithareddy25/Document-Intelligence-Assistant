
print("Checking project libraries...\n")

libraries = [
    "fastapi",
    "uvicorn",
    "streamlit",
    "fitz",
    "sentence_transformers",
    "chromadb",
    "google.genai",
    "sqlalchemy",
    "pydantic",
    "dotenv",
    "httpx",
    "pytest"
]

for library in libraries:
    try:
        __import__(library)
        print(f"{library}: Installed successfully")
    except ImportError as error:
        print(f"{library}: Import failed - {error}")

print("\nLibrary verification completed!")
