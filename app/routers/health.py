
from fastapi import APIRouter

from app.model import get_model
from app.schemas import HealthResponse


router = APIRouter(
    tags=["Health"]
)


@router.get(
    "/health",
    response_model=HealthResponse
)
def health_check():

    try:
        get_model()
        model_loaded = True

    except RuntimeError:
        model_loaded = False

    return HealthResponse(
        status="healthy" if model_loaded else "degraded",
        model_loaded=model_loaded,
        model_name="fideliai_v1.pkl"
    )
