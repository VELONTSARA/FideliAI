
from pathlib import Path
import pandas as pd

from evidently import Report
from evidently.presets import DataDriftPreset

from monitoring.logger import LOG_PATH

# Charger les prédictions collectées
current = pd.read_csv(LOG_PATH)

# Vérifier les données
if len(current) < 100:
    raise ValueError(
        "Il faut au moins 100 prédictions pour lancer ce test."
    )

# Colonnes à surveiller
columns = [
    "prediction",
    "prediction_probability"
]

current = current[columns].copy()

# Comparer les deux premières moitiés
reference = current.iloc[:len(current)//2]
recent = current.iloc[len(current)//2:]

# Créer le rapport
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

print("Rapport Prediction Drift généré !")
