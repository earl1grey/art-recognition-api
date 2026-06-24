from fastapi import APIRouter, File, HTTPException, UploadFile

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

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size_bytes": len(content),
        "message": "Image uploaded successfully",
    }