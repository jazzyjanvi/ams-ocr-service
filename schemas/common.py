from pydantic import BaseModel


class OCRWord(BaseModel):
    text: str
    confidence: float


class OCRConfidence(BaseModel):
    average: float
    minimum: float
    maximum: float
    total_words: int