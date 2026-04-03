from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "FastAPI Project"
    admin_email: str = "admin@example.com"
    database_url: str = "sqlite:///./test.db"
    secret_key: str = "your_secret_key"
    debug: bool = True

    class Config:
        env_file = ".env"

settings = Settings()