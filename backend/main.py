
from fastapi import FastAPI

from backend.routes.qa_routes import router as qa_router
from backend.routes.upload_routes import router as upload_router

app = FastAPI(
    title="Document Intelligence Assistant",
    description="AI-powered PDF question answering system",
    version="1.0.0"
)

# Question answering API
app.include_router(
    qa_router,
    prefix="/api",
    tags=["Question Answering"]
)

# PDF upload API
app.include_router(
    upload_router,
    prefix="/api",
    tags=["Document Upload"]
)


@app.get("/")
def home():
    return {
        "message": "Document Intelligence Assistant API is running!"
    }
