import os
import secrets
from typing import List
from pydantic import BaseModel

class Settings(BaseModel):
    PROJECT_NAME: str = "Neuro-Symbolic Multi-Agent Decision Support Platform"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = os.getenv("SECRET_KEY") or secrets.token_urlsafe(32)  # without a value, logins end with every restart
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./neurosymbolic.db")
    CORS_ORIGINS: List[str] = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000").split(",")
    MODEL_PATH: str = os.path.join(os.path.dirname(__file__), "../../../ml/artifacts/fraud_risk_model.joblib")
    RULES_PATH: str = os.path.join(os.path.dirname(__file__), "../../../knowledge_base/rules/financial_risk_rules.json")

settings = Settings()
