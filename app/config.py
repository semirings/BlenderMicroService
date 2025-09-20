from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "myservice"
    env: str = "dev"
    port: int = 8000
    log_level: str = "INFO"
    # database_url like: "postgresql+psycopg://user:pass@host/db" or "sqlite:///./app.db"
    database_url: str | None = None

    model_config = SettingsConfigDict(env_file=".env", env_prefix="MYSVC_")

settings = Settings()
