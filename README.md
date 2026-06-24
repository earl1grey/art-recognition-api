# Art Recognition API

Art Recognition API is a FastAPI project for analyzing artwork images.

The goal of the project is to let a user upload an image of a painting and receive information about the artwork, such as title, author, period, description, and current location.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pillow
- SQLAlchemy
- SQLite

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

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload

## API Endpoints

- `GET /health` — check if the API is running
- `POST /analyze/` — upload an image for analysis
- `GET /artworks/` — get all artworks
- `POST /artworks/` — add a new artwork to the database