from fastapi import FastAPI

from app.routers import analyze

app = FastAPI(
    title="Art Recognition API",
    description="API for analyzing artwork images and returning information about known paintings.",
    version="0.1.0",
)

app.include_router(analyze.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}