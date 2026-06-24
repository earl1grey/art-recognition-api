from io import BytesIO

from PIL import Image


def calculate_average_hash(image: Image.Image, hash_size: int = 8) -> str:
    image = image.convert("L")
    image = image.resize((hash_size, hash_size))

    pixels = list(image.getdata())
    average_pixel = sum(pixels) / len(pixels)

    bits = ["1" if pixel > average_pixel else "0" for pixel in pixels]

    return "".join(bits)


def get_image_info(content: bytes) -> dict:
    try:
        image = Image.open(BytesIO(content))
        image.load()
    except Exception:
        raise ValueError("Invalid image file")

    image_hash = calculate_average_hash(image)

    return {
        "format": image.format,
        "width": image.width,
        "height": image.height,
        "mode": image.mode,
        "hash": image_hash,
    }