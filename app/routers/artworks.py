from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Artwork
from app.schemas import ArtworkCreate, ArtworkRead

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