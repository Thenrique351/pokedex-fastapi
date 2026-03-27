from typing import Optional
from pydantic import BaseModel, Field


class PokemonBase(BaseModel):
    name: str = Field(..., example="Pikachu")
    type: str = Field(..., example="Electric")
    height: Optional[float] = Field(None, example=0.4)
    weight: Optional[float] = Field(None, example=6.0)
    abilities: Optional[str] = Field(None, example="Static,Lightning Rod")
    image_url: Optional[str] = Field(None, example="https://example.com/pikachu.png")


class PokemonCreate(PokemonBase):
    pass


class PokemonUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    abilities: Optional[str] = None
    image_url: Optional[str] = None


class Pokemon(PokemonBase):
    id: int

    class Config:
        from_attributes = True