from functools import lru_cache

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.utils.file_handler import validate_file
from app.document.pdf_processor import PDFProcessor
from app.document.image_processor import ImageProcessor
from app.services.analysis_service import AnalysisService


router = APIRouter()


@lru_cache
def get_analysis_service():
    # Load the LLM once instead of once per request.
    return AnalysisService()


@router.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...)
):

    try:

        file_bytes = await file.read()
        print("Filename:", file.filename)
        print("File size:", len(file_bytes))
        print("PDF header:", file_bytes[:10])

        extension = validate_file(
            file.filename or "",
            len(file_bytes)
        )

        if extension == ".pdf":
            processor = PDFProcessor()
            extracted_text = processor.process(file_bytes)

        else:
            processor = ImageProcessor()
            extracted_text = processor.process(file_bytes)

        if not extracted_text.strip():
            raise ValueError(
                "No readable text found in the document."
            )

        analysis = get_analysis_service().analyze(
            extracted_text
        )

        return {
            "filename": file.filename,
            "extracted_text": extracted_text,
            "analysis": analysis
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )