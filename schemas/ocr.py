from typing import List

from pydantic import BaseModel

from schemas.common import OCRWord, OCRConfidence


class ParsedData(BaseModel):
    full_text: str
    email: List[str]
    phone: List[str]
    date: List[str]
    amounts: List[str]


class PageResult(BaseModel):
    page: int
    document_type: str
    confidence: OCRConfidence
    ocr: List[OCRWord]
    parsed: ParsedData


class OCRResponse(BaseModel):
    filename: str
    file_type: str
    pages: int
    images: List[str]
    results: List[PageResult]
    message: str


class ImageOCRResponse(BaseModel):
    filename: str
    file_type: str
    document_type: str
    confidence: OCRConfidence
    ocr: List[OCRWord]
    parsed: ParsedData
    message: str