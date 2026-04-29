import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    APP_PORT             = int(os.getenv("APP_PORT", 5000))
    OPENROUTER_BASE_URL  = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
    OPENROUTER_TOKEN     = os.getenv("OPENROUTER_TOKEN")
    OPENROUTER_MODEL     = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    SQLALCHEMY_DATABASE_URI     = "sqlite:///db/data.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
