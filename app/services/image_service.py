from io import BytesIO

from PIL import Image


def get_image_info(content: bytes) -> dict:
    try:
        image = Image.open(BytesIO(content))
        image.load()
    except Exception:
        raise ValueError("Invalid image file")

    return {
        "format": image.format,
        "width": image.width,
        "height": image.height,
        "mode": image.mode,
    }