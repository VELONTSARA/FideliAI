
from pathlib import Path

from evidently import Report
from evidently.presets import DataDriftPreset

from monitoring.reference import load_reference, FEATURES


# 1. Charger les données de référence
reference = load_reference()

# Garder uniquement les 19 variables d'entrée
reference = reference[FEATURES]

# 2. Simuler un échantillon de données récentes
current = reference.sample(
    n=1000,
    random_state=42
)

# 3. Créer le rapport Data Drift
report = Report([
    DataDriftPreset(columns=FEATURES)
])

# 4. Exécuter la comparaison
snapshot = report.run(
    current_data=current,
    reference_data=reference
)

# 5. Enregistrer le rapport HTML
output_dir = Path("reports")
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "data_drift_test.html"

snapshot.save_html(str(output_file))

print("Rapport Data Drift généré avec succès !")
print(f"Fichier : {output_file}")
