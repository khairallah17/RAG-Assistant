from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "RAG Assistant"
    creator_email: str
    creator_github: str

    model_config = SettingsConfigDict(env_file=".env")
