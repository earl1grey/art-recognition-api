from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Artwork
from app.schemas import AnalyzeResponse
from app.services.image_service import get_image_info
from app.services.matching_service import find_best_match

router = APIRouter(prefix="/analyze", tags=["analysis"])


@router.post("/", response_model=AnalyzeResponse)
async def analyze_image(
    file: UploadFile = File(...),
    threshold: float = 0.85,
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

    artworks = db.query(Artwork).all()
    best_match = find_best_match(image_info["hash"], artworks)

    if best_match is None:
        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "size_bytes": len(content),
            "image": image_info,
            "matched": False,
            "similarity": None,
            "threshold": threshold,
            "artwork": None,
            "message": "No artworks found in database",
        }

    artwork = best_match["artwork"]
    similarity = best_match["similarity"]

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size_bytes": len(content),
        "image": image_info,
        "matched": similarity >= threshold,
        "similarity": similarity,
        "threshold": threshold,
        "artwork": {
            "id": artwork.id,
            "title": artwork.title,
            "author": artwork.author,
            "year": artwork.year,
            "style": artwork.style,
            "location": artwork.location,
            "description": artwork.description,
            "source_url": artwork.source_url,
        },
        "message": "Artwork analysis completed",
    }