from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_name: str = "TaskFlow API"
    mongodb_url: str
    database_name: str

    secret_key: str
    algorithm: str = "HS256"


settings = Settings()
