from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.pokemon import Pokemon, PokemonCreate, PokemonUpdate
from app.crud import pokemon as crud_pokemon

router = APIRouter(
    prefix="/pokemons",
    tags=["pokemons"],
)


@router.get("", response_model=List[Pokemon])
def read_pokemons(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all pokemons with pagination."""
    pokemons = crud_pokemon.get_pokemon(db, skip=skip, limit=limit)
    return pokemons


@router.get("/count", response_model=dict)
def read_pokemons_count(db: Session = Depends(get_db)):
    """Get total count of pokemons."""
    count = crud_pokemon.count_pokemons(db)
    return {"count": count}


@router.get("/{pokemon_id}", response_model=Pokemon)
def read_pokemon(pokemon_id: int, db: Session = Depends(get_db)):
    """Get a single pokemon by ID."""
    db_pokemon = crud_pokemon.get_pokemon_by_id(db, pokemon_id=pokemon_id)
    if db_pokemon is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pokemon not found",
        )
    return db_pokemon


@router.get("/name/{name}", response_model=Pokemon)
def read_pokemon_by_name(name: str, db: Session = Depends(get_db)):
    """Get a single pokemon by name."""
    db_pokemon = crud_pokemon.get_pokemon_by_name(db, name=name)
    if db_pokemon is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pokemon not found",
        )
    return db_pokemon


@router.post("", response_model=Pokemon, status_code=status.HTTP_201_CREATED)
def create_pokemon(pokemon: PokemonCreate, db: Session = Depends(get_db)):
    """Create a new pokemon."""
    return crud_pokemon.create_pokemon(db=db, pokemon=pokemon)


@router.put("/{pokemon_id}", response_model=Pokemon)
def update_pokemon(
    pokemon_id: int, pokemon: PokemonUpdate, db: Session = Depends(get_db)
):
    """Update an existing pokemon."""
    db_pokemon = crud_pokemon.update_pokemon(db=db, pokemon_id=pokemon_id, pokemon=pokemon)
    if db_pokemon is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pokemon not found",
        )
    return db_pokemon


@router.delete("/{pokemon_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pokemon(pokemon_id: int, db: Session = Depends(get_db)):
    """Delete a pokemon."""
    success = crud_pokemon.delete_pokemon(db=db, pokemon_id=pokemon_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pokemon not found",
        )