
from fastapi import FastAPI

SERVICE_NAME = "platform-api"
SERVICE_VERSION = "0.1.0"

app = FastAPI(
    title="Mini Cloud Platform API",
    description="Core API service for the Mini Cloud Platform.",
    version=SERVICE_VERSION,
)


@app.get("/")
def root():
    return {
        "service": SERVICE_NAME,
        "version": SERVICE_VERSION,
        "message": "Mini Cloud Platform is running",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": SERVICE_NAME,
    }
