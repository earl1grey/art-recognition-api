from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Artwork

router = APIRouter(prefix="/artworks", tags=["artworks"])


@router.get("/")
def get_artworks(db: Session = Depends(get_db)):
    artworks = db.query(Artwork).all()

    return artworks