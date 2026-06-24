from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.image_service import get_image_info

router = APIRouter(prefix="/analyze", tags=["analysis"])


@router.post("/")
async def analyze_image(file: UploadFile = File(...)):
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

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size_bytes": len(content),
        "image": image_info,
        "message": "Image analyzed successfully",
    }