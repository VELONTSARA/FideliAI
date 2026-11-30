
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.config import (
    APP_NAME,
    APP_VERSION,
    APP_DESCRIPTION
)

from app.model import load_model
from app.routers import health, predictions


# Chemins du projet
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
REPORTS_DIR = BASE_DIR / "reports"


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_model()
    yield


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRIPTION,
    lifespan=lifespan
)


# Fichiers statiques du frontend
app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR / "static"),
    name="static"
)

# Rapports HTML du monitoring
app.mount(
    "/reports",
    StaticFiles(directory=REPORTS_DIR),
    name="reports"
)


# Routes API
app.include_router(health.router)
app.include_router(predictions.router)


# Interface principale
@app.get("/", include_in_schema=False)
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


# Informations API
@app.get("/api")
def root():
    return {
        "message": "Bienvenue sur FidéliAI API",
        "version": APP_VERSION,
        "documentation": "/docs"
    }
