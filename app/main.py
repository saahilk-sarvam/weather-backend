from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi

from .models import FavouriteCreate, FavouritesResponse
from .storage import JsonFavouritesStore


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "favourites.json"
store = JsonFavouritesStore(DATA_FILE)

app = FastAPI(title="Weather Backend", version="0.1.0")

# Relative server URL so Swagger UI "Try it out" uses the same host as /docs
# (avoids localhost vs 127.0.0.1 cross-origin "Failed to fetch").
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        routes=app.routes,
    )
    openapi_schema["servers"] = [{"url": "/", "description": "Current host"}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:8000",
        "http://localhost:8000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/favourites", response_model=FavouritesResponse)
def add_favourite(payload: FavouriteCreate) -> FavouritesResponse:
    city = payload.city.strip()
    if not city:
        raise HTTPException(status_code=400, detail="City must not be empty.")
    favs = store.add(city)
    return FavouritesResponse(favourites=favs)


@app.get("/favourites", response_model=FavouritesResponse)
def list_favourites() -> FavouritesResponse:
    return FavouritesResponse(favourites=store.get_all())


@app.delete("/favourites/{city}", response_model=FavouritesResponse)
def delete_favourite(city: str) -> FavouritesResponse:
    city = city.strip()
    if not city:
        raise HTTPException(status_code=400, detail="City must not be empty.")
    removed, favs = store.remove(city)
    if not removed:
        raise HTTPException(status_code=404, detail="City not found in favourites.")
    return FavouritesResponse(favourites=favs)

