import os

class Settings:
    PROJECT_NAME: str = "FastAPI Project"
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", 
        "postgresql://postgres:password@localhost:5432/db_name"
    )

settings = Settings()
