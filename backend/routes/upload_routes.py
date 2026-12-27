
import os
import uuid

from fastapi import APIRouter, UploadFile, File, HTTPException

from backend.services.document_processor import process_document

router = APIRouter()

UPLOAD_FOLDER = "data"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    document_id = uuid.uuid4().hex
    unique_filename = f"{document_id}.pdf"

    file_path = os.path.join(
        UPLOAD_FOLDER,
        unique_filename
    )

    try:
        content = await file.read()

        if not content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file."
            )

        with open(file_path, "wb") as pdf_file:
            pdf_file.write(content)

        result = process_document(
            file_path,
            document_id=document_id
        )

        return {
            "message": "PDF uploaded and processed successfully!",
            "document_id": document_id,
            "filename": unique_filename,
            "result": result
        }

    except HTTPException:
        raise

    except Exception as error:
        if os.path.exists(file_path):
            os.remove(file_path)

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        await file.close()
