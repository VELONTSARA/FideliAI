
from pathlib import Path
import pandas as pd

# Chemin du dataset
DATA_PATH = Path("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Variables utilisées par le modèle
FEATURES = [
    "gender", "SeniorCitizen", "Partner", "Dependents",
    "tenure", "PhoneService", "MultipleLines", "InternetService",
    "OnlineSecurity", "OnlineBackup", "DeviceProtection",
    "TechSupport", "StreamingTV", "StreamingMovies", "Contract",
    "PaperlessBilling", "PaymentMethod", "MonthlyCharges",
    "TotalCharges"
]


def load_reference():
    df = pd.read_csv(DATA_PATH)

    # Conversion de TotalCharges
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

    # Suppression des lignes incomplètes
    df = df.dropna(subset=FEATURES + ["Churn"])

    # Données de référence
    reference = df[FEATURES + ["Churn"]].copy()

    return reference


if __name__ == "__main__":
    reference = load_reference()

    print("Dimensions :", reference.shape)
    print("\nValeurs manquantes :")
    print(reference.isnull().sum())
    print("\nRépartition de Churn :")
    print(reference["Churn"].value_counts())
