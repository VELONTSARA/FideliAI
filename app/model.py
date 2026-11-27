
import joblib
import pandas as pd

from app.config import MODEL_PATH, CHURN_THRESHOLD


# Variable globale du modèle
model = None


def load_model():
    """Charge le modèle ML depuis le fichier PKL."""

    global model

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Modèle introuvable : {MODEL_PATH}"
        )

    model = joblib.load(MODEL_PATH)

    return model


def get_model():
    """Retourne le modèle chargé."""

    if model is None:
        raise RuntimeError(
            "Le modèle n'est pas encore chargé."
        )

    return model


def predict_customer(customer_data: dict):
    """Effectue une prédiction pour un client."""

    ml_model = get_model()

    # Convertir les données en DataFrame
    input_data = pd.DataFrame([customer_data])

    # Prédiction de classe
    prediction = int(ml_model.predict(input_data)[0])

    # Probabilité de départ
    probability = float(
        ml_model.predict_proba(input_data)[0][1]
    )

    # Interprétation du résultat
    churn = int(probability >= CHURN_THRESHOLD)

    return {
        "churn": churn,
        "churn_label": "Yes" if churn == 1 else "No",
        "churn_probability": round(probability, 4),
        "risk": "High" if churn == 1 else "Low"
    }
