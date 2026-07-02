from fastapi import APIRouter

# Create a router object
router = APIRouter()

# Health check endpoint
@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "AMS OCR Service",
        "message": "Service is healthy"
    }