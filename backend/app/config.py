from pydantic import BaseSettings
from typing import List, Dict, Any

class Settings(BaseSettings):
    # Database settings
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "postgres"
    DB_PASS: str = "postgres"
    DB_NAME: str = "football_data"
    DATABASE_URL: str = "postgresql://postgres.ijlrpeshavgnwqnsubbu:BSrLq7s4IxdTQKea@aws-1-eu-north-1.pooler.supabase.com:5432/postgres"
    DB_CONNECT_ARGS: Dict[str, Any] = {
        "connect_args": {
            "sslmode": "require"
        }
    }
    DB_SSL_REQUIRED: bool = True

    # API settings
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",  # For Vite default port
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
    ]
    CORS_ALLOW_CREDENTIALS: bool = True
    API_DEBUG: bool = True

    # Database connection settings
    DB_MAX_RETRIES: int = 3
    DB_RETRY_DELAY: int = 5
    DB_REQUIRED: bool = False  # Set to False to allow app to start without DB

    class Config:
        env_file = ".env"

settings = Settings()
