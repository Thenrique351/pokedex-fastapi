from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.pokemon import Pokemon
from app.schemas.pokemon import PokemonCreate, PokemonUpdate


def get_pokemon(db: Session, skip: int = 0, limit: int = 100) -> List[Pokemon]:
    """Get all pokemons with pagination."""
    return db.query(Pokemon).offset(skip).limit(limit).all()


def get_pokemon_by_id(db: Session, pokemon_id: int) -> Optional[Pokemon]:
    """Get a single pokemon by ID."""
    return db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()


def get_pokemon_by_name(db: Session, name: str) -> Optional[Pokemon]:
    """Get a single pokemon by name."""
    return db.query(Pokemon).filter(func.lower(Pokemon.name) == name.lower()).first()


def create_pokemon(db: Session, pokemon: PokemonCreate) -> Pokemon:
    """Create a new pokemon."""
    db_pokemon = Pokemon(**pokemon.model_dump())
    db.add(db_pokemon)
    db.commit()
    db.refresh(db_pokemon)
    return db_pokemon


def update_pokemon(db: Session, pokemon_id: int, pokemon: PokemonUpdate) -> Optional[Pokemon]:
    """Update an existing pokemon."""
    db_pokemon = db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()
    if db_pokemon:
        update_data = pokemon.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_pokemon, key, value)
        db.commit()
        db.refresh(db_pokemon)
    return db_pokemon


def delete_pokemon(db: Session, pokemon_id: int) -> bool:
    """Delete a pokemon."""
    db_pokemon = db.query(Pokemon).filter(Pokemon.id == pokemon_id).first()
    if db_pokemon:
        db.delete(db_pokemon)
        db.commit()
        return True
    return False


def count_pokemons(db: Session) -> int:
    """Count total pokemons."""
    return db.query(Pokemon).count()