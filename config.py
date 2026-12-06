import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./games.db")
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
