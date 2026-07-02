from fastapi import APIRouter, UploadFile, File
from services.scan_service import process_document
from schemas.ocr import OCRResponse

router = APIRouter()


@router.post(
    "/scan",
    response_model=OCRResponse,
    summary="Scan a document using OCR",
    description="Upload a PDF document to extract OCR text, classify the document, calculate confidence, and return structured information."
)
async def scan_document(file: UploadFile = File(...)):
    return await process_document(file)