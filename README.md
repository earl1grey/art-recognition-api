# Art Recognition API

Art Recognition API is a FastAPI backend service for analyzing artwork images.

The user can upload an image of a painting, and the API compares it with artwork fingerprints stored in the local database. If a similar artwork is found, the service returns metadata such as title, author, year, style, current location, description, and source URL.

The project also supports importing artwork metadata and reference image fingerprints from The Metropolitan Museum of Art Collection API.

## Features

- Upload JPG and PNG images for analysis
- Generate simple visual fingerprints for images
- Store artwork metadata in SQLite
- Match uploaded images with known artworks
- Configure similarity threshold
- Add artworks manually or with a reference image
- Import artworks from The Met Museum API
- Skip duplicate artworks during import
- Run with Docker Compose
- Basic API tests with pytest

## Tech Stack

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pillow
- Requests
- pytest
- Docker
- Docker Compose

## Project Structure

```text
app/
├── routers/
│   ├── analyze.py
│   └── artworks.py
├── services/
│   ├── image_service.py
│   └── matching_service.py
├── database.py
├── main.py
├── models.py
└── schemas.py

scripts/
└── import_from_met.py

tests/
└── test_api.py
```

## Run Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

For Windows Git Bash:

```bash
source .venv/Scripts/activate
```

API docs:

```text
http://127.0.0.1:8000/docs
```

## Run with Docker Compose

```bash
docker compose up --build
```

API docs:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

- GET /health - check if the API is running
- GET /artworks/ - get all artworks
- POST /artworks/ - add an artwork manually with an existing image hash
- POST /artworks/upload - add an artwork with a reference image
- POST /analyze/ - upload an image and compare it with artworks from the database

## Import Artworks from The Met API

```bash
python -m scripts.import_from_met --query "van gogh" --limit 3
```

The script imports artwork metadata and reference image fingerprints from The Metropolitan Museum of Art Collection API.

## Run Tests

```bash
pytest
```

## Current Status

The project is an MVP. It can match uploaded images with artworks already stored in the database using a simple average hash algorithm.

This approach works best when the uploaded image is close to the reference image. It is not a full machine learning recognition system yet.
