from io import BytesIO

from fastapi.testclient import TestClient
from PIL import Image

from app.database import Base, engine
from app.main import app


client = TestClient(app)


def create_test_image(color: tuple[int, int, int]) -> BytesIO:
    image = Image.new("RGB", (100, 100), color=color)
    image_file = BytesIO()
    image.save(image_file, format="PNG")
    image_file.seek(0)

    return image_file


def setup_function():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_artwork():
    response = client.post(
        "/artworks/",
        json={
            "title": "Red Painting",
            "author": "Test Author",
            "image_hash": "11110000",
            "year": "2026",
            "style": "Test Style",
            "location": "Test Museum",
            "description": "Test description",
            "source_url": "https://example.com/artwork",
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Red Painting"
    assert data["author"] == "Test Author"
    assert data["source_url"] == "https://example.com/artwork"


def test_analyze_image_without_artworks():
    image = create_test_image((255, 0, 0))

    response = client.post(
        "/analyze/",
        files={"file": ("test.png", image, "image/png")},
    )

    assert response.status_code == 200
    data = response.json()

    assert data["matched"] is False
    assert data["message"] == "No artworks found in database"


def test_analyze_image_with_matching_artwork():
    image = create_test_image((255, 0, 0))

    analyze_response = client.post(
        "/analyze/",
        files={"file": ("test.png", image, "image/png")},
    )

    image_hash = analyze_response.json()["image"]["hash"]

    client.post(
        "/artworks/",
        json={
            "title": "Red Painting",
            "author": "Test Author",
            "image_hash": image_hash,
        },
    )

    similar_image = create_test_image((255, 0, 0))

    response = client.post(
        "/analyze/",
        files={"file": ("similar.png", similar_image, "image/png")},
    )

    data = response.json()

    assert response.status_code == 200
    assert data["matched"] is True
    assert data["similarity"] == 1.0
    assert data["artwork"]["title"] == "Red Painting"