from fastapi import FastAPI

app = FastAPI(
    title="Art Recognition API",
    description="API for analyzing artwork images and returning information about known paintings.",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}