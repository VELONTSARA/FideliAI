
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from monitoring.reference import DATA_PATH, FEATURES


# 1. Charger les données
df = pd.read_csv(DATA_PATH)

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

df = df.dropna(subset=FEATURES + ["Churn"])

X = df[FEATURES]
y = df["Churn"].map({"No": 0, "Yes": 1})


# 2. Reproduire le découpage initial
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# 3. Charger le modèle
model = joblib.load("models/fideliai_v1.pkl")


# 4. Effectuer les prédictions
y_pred = model.predict(X_test)


# 5. Calculer les métriques
metrics = {
    "Accuracy": accuracy_score(y_test, y_pred),
    "Precision": precision_score(y_test, y_pred),
    "Recall": recall_score(y_test, y_pred),
    "F1-score": f1_score(y_test, y_pred)
}

print("\n===== FIDÉLIAI PERFORMANCE =====")

for name, value in metrics.items():
    print(f"{name}: {value:.4f} ({value:.2%})")

print("\nMatrice de confusion :")
print(confusion_matrix(y_test, y_pred))

print("\nRapport détaillé :")
print(classification_report(y_test, y_pred))


# 6. Préparer le dossier des rapports
output_dir = Path("reports")
output_dir.mkdir(exist_ok=True)


# 7. Générer la matrice de confusion
fig, ax = plt.subplots(figsize=(6, 5))

ConfusionMatrixDisplay.from_predictions(
    y_test,
    y_pred,
    display_labels=["No Churn", "Churn"],
    cmap="Blues",
    ax=ax
)

plt.title("FidéliAI - Confusion Matrix")
plt.tight_layout()

image_path = output_dir / "confusion_matrix.png"

fig.savefig(image_path)
plt.close(fig)


# 8. Générer le rapport HTML
html = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>FidéliAI - Performance Monitoring</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background: #f5f7fa;
            color: #333;
        }

        h1 {
            color: #245c45;
        }

        table {
            border-collapse: collapse;
            background: white;
            width: 100%;
            max-width: 600px;
        }

        th, td {
            border: 1px solid #ddd;
            padding: 14px;
            text-align: left;
        }

        th {
            background: #245c45;
            color: white;
        }

        img {
            max-width: 600px;
            width: 100%;
            margin-top: 20px;
        }

        .info {
            background: white;
            padding: 15px;
            margin-top: 20px;
            border-radius: 8px;
        }
    </style>
</head>

<body>

    <h1>FidéliAI - Performance Monitoring</h1>

    <p>Évaluation des performances du modèle de prédiction du churn.</p>

    <div class="info">
        <h2>Informations</h2>
        <p>Dataset de test : 20 %</p>
        <p>Random state : 42</p>
        <p>Nombre de clients testés : """ + str(len(y_test)) + """</p>
    </div>

    <h2>Résultats des métriques</h2>

    <table>
        <tr>
            <th>Métrique</th>
            <th>Résultat</th>
        </tr>
"""

for name, value in metrics.items():
    html += f"""
        <tr>
            <td>{name}</td>
            <td>{value:.4f} ({value:.2%})</td>
        </tr>
    """


html += """
    </table>

    <h2>Matrice de confusion</h2>

    <img src="confusion_matrix.png"
         alt="Matrice de confusion FidéliAI">

    <h2>Rapport détaillé</h2>

    <pre>
""" + classification_report(y_test, y_pred) + """
    </pre>

</body>
</html>
"""


# 9. Enregistrer le rapport
report_path = output_dir / "performance_report.html"

report_path.write_text(html, encoding="utf-8")

print("\nRapport HTML généré :", report_path)
print("Fichier image :", image_path)
