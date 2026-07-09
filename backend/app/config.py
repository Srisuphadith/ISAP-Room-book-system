from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql+psycopg2://appuser:apppassword@localhost:5432/appdb"
    secret_key: str = "change_this_secret_key_in_production"
    algorithm: str = "HS256"
    allow_origin_url: str = "http://localhost:3000"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7

    class Config:
        env_file = ".env"


settings = Settings()
