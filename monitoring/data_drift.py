
import os
from pathlib import Path

import pandas as pd
import psycopg

from dotenv import load_dotenv
from evidently import Report
from evidently.presets import DataDriftPreset

from monitoring.reference import load_reference, FEATURES


# Charger le fichier .env
ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL non configurée.")


# Charger les données de référence depuis le CSV
reference = load_reference()
reference = reference[FEATURES].copy()


# Récupérer les caractéristiques clients depuis Supabase
query = """
    SELECT
        gender,
        seniorcitizen AS "SeniorCitizen",
        partner AS "Partner",
        dependents AS "Dependents",
        tenure,
        phoneservice AS "PhoneService",
        multiplelines AS "MultipleLines",
        internetservice AS "InternetService",
        onlinesecurity AS "OnlineSecurity",
        onlinebackup AS "OnlineBackup",
        deviceprotection AS "DeviceProtection",
        techsupport AS "TechSupport",
        streamingtv AS "StreamingTV",
        streamingmovies AS "StreamingMovies",
        contract AS "Contract",
        paperlessbilling AS "PaperlessBilling",
        paymentmethod AS "PaymentMethod",
        monthlycharges AS "MonthlyCharges",
        totalcharges AS "TotalCharges"
    FROM prediction_logs
    ORDER BY created_at ASC
"""

with psycopg.connect(DATABASE_URL) as conn:
    current = pd.read_sql_query(query, conn)


# Vérifier les données récupérées
if current.empty:
    raise ValueError("Aucune donnée client disponible dans Supabase.")

current["TotalCharges"] = pd.to_numeric(
    current["TotalCharges"], errors="coerce"
)

current = current.dropna(subset=FEATURES)

if current.empty:
    raise ValueError("Aucune donnée client exploitable après nettoyage.")


print(f"Clients de référence : {len(reference)}")
print(f"Clients actuels : {len(current)}")


# Générer le rapport Data Drift
report = Report([
    DataDriftPreset(columns=FEATURES)
])

snapshot = report.run(
    reference_data=reference,
    current_data=current[FEATURES]
)


# Enregistrer le rapport
output_dir = ROOT_DIR / "reports"
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "data_drift.html"

snapshot.save_html(str(output_file))

print("Rapport Data Drift généré depuis Supabase !")
print(f"Fichier : {output_file}")
