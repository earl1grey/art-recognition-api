from pydantic import BaseModel


class ArtworkCreate(BaseModel):
    title: str
    author: str
    image_hash: str
    year: str | None = None
    style: str | None = None
    location: str | None = None
    description: str | None = None
    source_url: str | None = None


class ArtworkRead(ArtworkCreate):
    id: int

    model_config = {
        "from_attributes": True
    }


class ImageInfo(BaseModel):
    format: str | None = None
    width: int
    height: int
    mode: str
    hash: str


class MatchedArtwork(BaseModel):
    id: int
    title: str
    author: str
    year: str | None = None
    style: str | None = None
    location: str | None = None
    description: str | None = None
    source_url: str | None = None


class AnalyzeResponse(BaseModel):
    filename: str | None
    content_type: str | None
    size_bytes: int
    image: ImageInfo
    matched: bool
    similarity: float | None = None
    threshold: float
    artwork: MatchedArtwork | None = None
    message: str