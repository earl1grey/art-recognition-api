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