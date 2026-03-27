from sqlalchemy import Column, Integer, String, Float

from app.db.database import Base


class Pokemon(Base):
    __tablename__ = "pokemons"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(String)
    height = Column(Float)
    weight = Column(Float)
    abilities = Column(String)  # Stored as comma-separated string
    image_url = Column(String, nullable=True)