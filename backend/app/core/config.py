import os
from pathlib import Path

try:
    from dotenv import load_dotenv

    # Loads backend/.env if it exists. The file is ignored by git.
    load_dotenv(Path(__file__).resolve().parents[2] / ".env")
except ImportError:
    pass


class Settings:
    PROJECT_NAME: str = "FaiNance"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")

    def __init__(self):
        if not self.DATABASE_URL:
            raise RuntimeError(
                "DATABASE_URL is not set. Copy backend/.env.example to "
                "backend/.env and fill in your Postgres credentials."
            )


settings = Settings()
