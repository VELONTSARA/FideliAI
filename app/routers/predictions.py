
from fastapi import APIRouter, HTTPException

from app.schemas import CustomerData, PredictionResponse
from app.model import predict_customer


router = APIRouter(
    tags=["Predictions"]
)


@router.post(
    "/predict",
    response_model=PredictionResponse
)
def predict(data: CustomerData):

    try:
        result = predict_customer(
            data.model_dump()
        )

        return result

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Erreur lors de la prédiction."
        ) from error
