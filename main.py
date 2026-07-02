from fastapi import FastAPI
from routes.health import router as health_router
from routes.scan import router as scan_router

app = FastAPI(
    title="AMS OCR Service",
    description="OCR Microservice for the AMS Project",
    version="1.0.0"
)

# Include Health Routes
app.include_router(health_router)
app.include_router(scan_router)

# Home Endpoint
@app.get("/")
def home():
    return {
        "status": "success",
        "message": "AMS OCR Service is Running",
        "version": "1.0.0"
    }