
from pydantic import BaseModel, Field, ConfigDict


class CustomerData(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    gender: str = "Male"
    SeniorCitizen: int = Field(default=0, ge=0, le=1)
    Partner: str = "Yes"
    Dependents: str = "No"
    tenure: int = Field(default=12, ge=0)
    PhoneService: str = "Yes"
    MultipleLines: str = "No"
    InternetService: str = "Fiber optic"
    OnlineSecurity: str = "No"
    OnlineBackup: str = "Yes"
    DeviceProtection: str = "No"
    TechSupport: str = "No"
    StreamingTV: str = "Yes"
    StreamingMovies: str = "Yes"
    Contract: str = "Month-to-month"
    PaperlessBilling: str = "Yes"
    PaymentMethod: str = "Electronic check"
    MonthlyCharges: float = Field(default=85.5, ge=0)
    TotalCharges: float = Field(default=1026.0, ge=0)


class PredictionResponse(BaseModel):
    """Résultat de la prédiction."""

    churn: int
    churn_label: str
    churn_probability: float
    risk: str


class HealthResponse(BaseModel):
    """État de l'API."""

    status: str
    model_loaded: bool
    model_name: str
