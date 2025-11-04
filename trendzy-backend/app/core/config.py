from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Trendzy"
    debug: bool = True
    database_url: str = "sqlite:///./trendzy.db"  # temporary DB
    jwt_secret_key: str = "supersecret"
    jwt_algorithm: str = "HS256"

    class Config:
        env_file = ".env"

settings = Settings()
