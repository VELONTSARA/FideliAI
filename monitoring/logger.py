
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

from monitoring.reference import FEATURES


# Charger le fichier .env situé à la racine du projet
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH)


def log_prediction(customer_data: dict, result: dict):
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        print("DATABASE_URL non configurée.")
        return

    columns = [
        "gender", "seniorcitizen", "partner", "dependents",
        "tenure", "phoneservice", "multiplelines", "internetservice",
        "onlinesecurity", "onlinebackup", "deviceprotection",
        "techsupport", "streamingtv", "streamingmovies",
        "contract", "paperlessbilling", "paymentmethod",
        "monthlycharges", "totalcharges",
        "prediction", "prediction_probability"
    ]

    values = [
        customer_data[feature] for feature in FEATURES
    ] + [
        result["churn"],
        result["churn_probability"]
    ]

    placeholders = ", ".join(["%s"] * len(values))
    column_names = ", ".join(columns)

    query = f"""
        INSERT INTO prediction_logs ({column_names})
        VALUES ({placeholders})
    """

    try:
        with psycopg.connect(database_url) as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, values)

        print("Prédiction enregistrée dans Supabase.")

    except Exception as error:
        print(f"Erreur Supabase : {error}")
