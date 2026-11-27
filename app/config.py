
from pathlib import Path

# Racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Configuration de l'application
APP_NAME = "FidéliAI API"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = (
    "API de prédiction du désabonnement "
    "des clients d'un opérateur télécom."
)

# Configuration du modèle
MODEL_PATH = BASE_DIR / "models" / "fideliai_v1.pkl"

# Configuration des prédictions
CHURN_THRESHOLD = 0.5

# Configuration du serveur
HOST = "0.0.0.0"
PORT = 8000
