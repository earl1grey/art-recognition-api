from fastapi import FastAPI

from app.database import Base, engine
from app.routers import analyze, artworks

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Art Recognition API",
    description="API for analyzing artwork images and returning information about known paintings.",
    version="0.1.0",
)

app.include_router(analyze.router)
app.include_router(artworks.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}