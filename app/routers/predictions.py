
from fastapi import APIRouter, HTTPException

from app.schemas import CustomerData, PredictionResponse
from app.model import predict_customer
from monitoring.logger import log_prediction

router = APIRouter(tags=["Predictions"])


@router.post(
    "/predict",
    response_model=PredictionResponse
)
def predict(data: CustomerData):

    try:
        customer_data = data.model_dump()

        # Effectuer la prédiction
        result = predict_customer(customer_data)

        # Enregistrer pour le monitoring
        log_prediction(customer_data, result)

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
