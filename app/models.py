from pydantic import BaseModel, Field


class FavouriteCreate(BaseModel):
    city: str = Field(..., min_length=1, max_length=100)


class FavouritesResponse(BaseModel):
    favourites: list[str]

