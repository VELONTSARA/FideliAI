
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import (
    APP_NAME,
    APP_VERSION,
    APP_DESCRIPTION
)

from app.model import load_model

from app.routers import health, predictions


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Chargement du modèle au démarrage
    load_model()

    yield

    # Nettoyage à l'arrêt
    pass


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRIPTION,
    lifespan=lifespan
)


# Enregistrement des routes
app.include_router(health.router)
app.include_router(predictions.router)


@app.get("/")
def root():

    return {
        "message": "Bienvenue sur FidéliAI API",
        "version": APP_VERSION,
        "documentation": "/docs"
    }
