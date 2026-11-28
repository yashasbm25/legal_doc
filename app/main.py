from fastapi import FastAPI

from app.core.config import settings
from app.api.routes import router


app = FastAPI(
    title=settings.APP_NAME,
    description="Multimodal Legal Document Intelligence API",
    version="1.0.0"
)

app.include_router(
    router,
    prefix="/api",
    tags=["Document Analysis"]
)


@app.get("/")
def home():

    return {
        "message": "Legal Document Intelligence API is running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }