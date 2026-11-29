
from pathlib import Path
from datetime import datetime, timezone
import pandas as pd

from monitoring.reference import FEATURES

LOG_PATH = Path("monitoring/predictions.csv")


def log_prediction(customer_data: dict, result: dict):
    """Enregistre une prédiction pour le monitoring."""

    row = {
        **{feature: customer_data[feature] for feature in FEATURES},
        "prediction": result["churn"],
        "prediction_probability": result["churn_probability"],
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    df = pd.DataFrame([row])

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(
        LOG_PATH,
        mode="a",
        header=not LOG_PATH.exists(),
        index=False
    )
