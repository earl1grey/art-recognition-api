# Art Recognition API

Art Recognition API is a FastAPI project for analyzing artwork images.

The goal of the project is to let a user upload an image of a painting and receive information about the artwork, such as title, author, period, description, and current location.

The API now generates a simple average hash for uploaded images. This hash will be used later to compare an uploaded image with reference artworks stored in the database.

The API compares uploaded images with stored artwork fingerprints using Hamming similarity.

The API stores artwork metadata, including title, author, style, location, description and source URL.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pillow
- SQLAlchemy
- SQLite
- pytest
- Requests
- Docker
- Docker Compose

## Current Status

First project setup:
- FastAPI application created
- health-check endpoint added
- image upload endpoint added
- JPG and PNG validation added
- basic image analysis added
- image width, height, format and color mode are returned
- SQLite database connected
- Artwork model added
- endpoint for listing artworks added
- endpoint for creating artwork records added
- Pydantic schemas added for request and response validation
- image fingerprint generation added
- image hash field added to artwork records
- artwork records can now store image fingerprints
- image hashes can now be compared
- analyze endpoint returns the closest artwork from the database
- basic API tests added
- artwork records can be created directly from uploaded reference images
- source URL field added for artwork records
- configurable similarity threshold added
- response schemas added for image analysis
- import script for The Met Museum API added
- duplicate artworks are skipped during import
- Docker Compose setup added

## Run Locally

pip install -r requirements.txt
uvicorn app.main:app --reload

## API Endpoints

- `GET /health` — check if the API is running
- `POST /analyze/` — upload an image and compare it with artworks from the database. Optional query parameter: `threshold`.
- `GET /artworks/` — get all artworks
- `POST /artworks/` — add a new artwork to the database
- `POST /artworks/upload` — add a new artwork with a reference image

## Tests

pytest

## Import Artworks from The Met API

python -m scripts.import_from_met --query "van gogh" --limit 3

## Run with Docker Compose

docker compose up --build

API will be available at:

http://127.0.0.1:8000/docs
