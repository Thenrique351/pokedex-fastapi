from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.database import engine, Base
from app.routers import pokemon_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    # Startup: Create database tables
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown: Clean up resources if needed
    pass


app = FastAPI(
    title="Pokedex API",
    description="A REST API for managing Pokemon data",
    version="1.0.0",
    lifespan=lifespan,
)

# Include routers
app.include_router(pokemon_router)


@app.get("/")
def root():
    """Root endpoint."""
    return {"message": "Welcome to Pokedex API"}


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}