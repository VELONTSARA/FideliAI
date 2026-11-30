
import os
from pathlib import Path

import pandas as pd
import psycopg

from dotenv import load_dotenv
from evidently import Report
from evidently.presets import DataDriftPreset

load_dotenv()
# Connexion à Supabase
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL non configurée.")


# Récupérer les prédictions depuis Supabase
query = """
    SELECT prediction, prediction_probability, created_at
    FROM prediction_logs
    ORDER BY created_at ASC
"""

with psycopg.connect(DATABASE_URL) as conn:
    current = pd.read_sql(query, conn)


# Vérifier les données
if len(current) < 100:
    raise ValueError(
        f"Il faut au moins 100 prédictions. "
        f"Données disponibles : {len(current)}"
    )


# Colonnes à surveiller
columns = [
    "prediction",
    "prediction_probability"
]

current = current[columns].copy()

# Séparer les anciennes et les récentes prédictions
split_index = len(current) // 2

reference = current.iloc[:split_index]
recent = current.iloc[split_index:]


# Générer le rapport Evidently
report = Report([
    DataDriftPreset(columns=columns)
])

snapshot = report.run(
    reference_data=reference,
    current_data=recent
)


# Enregistrer le rapport
output_dir = Path("reports")
output_dir.mkdir(exist_ok=True)

snapshot.save_html(
    str(output_dir / "prediction_drift.html")
)

print("Rapport Prediction Drift généré depuis Supabase !")
