
import pandas as pd
import requests

from monitoring.reference import DATA_PATH, FEATURES

API_URL = "http://localhost:8000/predict"

# Charger le dataset
df = pd.read_csv(DATA_PATH)

# Préparer les données
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)
df = df.dropna(subset=FEATURES)

# Sélectionner 100 clients
samples = df.sample(n=100, random_state=42)

success = 0
errors = 0

for _, customer in samples.iterrows():

    payload = customer[FEATURES].to_dict()

    # Conversion des types NumPy en types Python
    payload = {
        key: value.item() if hasattr(value, "item") else value
        for key, value in payload.items()
    }

    try:
        response = requests.post(
            API_URL,
            json=payload,
            timeout=10
        )

        response.raise_for_status()
        success += 1

    except requests.RequestException as error:
        errors += 1
        print("Erreur :", error)

print("\n--- Résultat des tests ---")
print("Prédictions réussies :", success)
print("Erreurs :", errors)
