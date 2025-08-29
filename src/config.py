import os

# Load environment variables from .env file
from dotenv import load_dotenv, find_dotenv

# Load environment variables
load_dotenv(find_dotenv(), override=True)

# Configuration settings
class Config:
    MODEL_ID = os.getenv("MODEL_ID", "default_model_id")
    OPENROUTER_URL = os.getenv("OPENROUTER_URL", "https://default-url.com/api")
    MAX_CONTEXT_CHARS = int(os.getenv("MAX_CONTEXT_CHARS", "6000"))
    DEBUG = os.getenv("DEBUG", "0") == "1"