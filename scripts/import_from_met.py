import argparse
from urllib.parse import urlencode

import requests

from app.database import Base, SessionLocal, engine
from app.models import Artwork
from app.services.image_service import get_image_info


MET_API_URL = "https://collectionapi.metmuseum.org/public/collection/v1"


def fetch_json(url: str) -> dict:
    response = requests.get(url, timeout=20)
    response.raise_for_status()

    return response.json()


def search_artworks(query: str) -> list[int]:
    params = urlencode({"hasImages": "true", "q": query})
    data = fetch_json(f"{MET_API_URL}/search?{params}")

    return data.get("objectIDs") or []


def fetch_artwork(object_id: int) -> dict:
    return fetch_json(f"{MET_API_URL}/objects/{object_id}")


def download_image(image_url: str) -> bytes:
    response = requests.get(image_url, timeout=30)
    response.raise_for_status()

    return response.content


def build_description(data: dict) -> str:
    parts = [
        data.get("objectName"),
        data.get("medium"),
        data.get("department"),
    ]

    return ". ".join(part for part in parts if part)


def import_from_met(query: str, limit: int) -> int:
    Base.metadata.create_all(bind=engine)

    object_ids = search_artworks(query)
    imported_count = 0

    db = SessionLocal()

    try:
        for object_id in object_ids:
            if imported_count >= limit:
                break

            data = fetch_artwork(object_id)
            image_url = data.get("primaryImageSmall") or data.get("primaryImage")
            source_url = data.get("objectURL")

            if source_url:
                existing_artwork = db.query(Artwork).filter(Artwork.source_url == source_url).first()

                if existing_artwork:
                    continue

            if not image_url:
                continue

            image_content = download_image(image_url)
            image_info = get_image_info(image_content)

            artwork = Artwork(
                title=data.get("title") or "Untitled",
                author=data.get("artistDisplayName") or "Unknown artist",
                year=data.get("objectDate"),
                style=data.get("classification"),
                location=data.get("repository") or "The Metropolitan Museum of Art",
                description=build_description(data),
                source_url=source_url,
                image_hash=image_info["hash"],
            )

            db.add(artwork)
            imported_count += 1

        db.commit()

    finally:
        db.close()

    return imported_count


def main():
    parser = argparse.ArgumentParser(
        description="Import artwork metadata and reference images from The Met API."
    )
    parser.add_argument("--query", required=True, help="Search query, for example: van gogh")
    parser.add_argument("--limit", type=int, default=5, help="Number of artworks to import")

    args = parser.parse_args()

    imported_count = import_from_met(args.query, args.limit)

    print(f"Imported artworks: {imported_count}")


if __name__ == "__main__":
    main()