from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Artwork
from app.schemas import ArtworkCreate, ArtworkRead
from app.services.image_service import get_image_info

router = APIRouter(prefix="/artworks", tags=["artworks"])


@router.get("/", response_model=list[ArtworkRead])
def get_artworks(db: Session = Depends(get_db)):
    artworks = db.query(Artwork).all()

    return artworks


@router.post("/", response_model=ArtworkRead)
def create_artwork(artwork_data: ArtworkCreate, db: Session = Depends(get_db)):
    artwork = Artwork(**artwork_data.model_dump())

    db.add(artwork)
    db.commit()
    db.refresh(artwork)

    return artwork


@router.post("/upload", response_model=ArtworkRead)
async def create_artwork_with_image(
    title: str = Form(...),
    author: str = Form(...),
    file: UploadFile = File(...),
    year: str | None = Form(None),
    style: str | None = Form(None),
    location: str | None = Form(None),
    description: str | None = Form(None),
    source_url: str | None = Form(None),
    db: Session = Depends(get_db),
):
    allowed_types = ["image/jpeg", "image/png"]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only JPG and PNG images are supported",
        )

    content = await file.read()

    try:
        image_info = get_image_info(content)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    artwork = Artwork(
        title=title,
        author=author,
        year=year,
        style=style,
        location=location,
        description=description,
        source_url=source_url,
        image_hash=image_info["hash"],
    )

    db.add(artwork)
    db.commit()
    db.refresh(artwork)

    return artwork