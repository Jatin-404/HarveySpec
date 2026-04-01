from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Legal Document Intelligence Agent"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True

    # Ollama
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.1:8b"

    # Paths
    UPLOAD_DIR: str = "/tmp/legal_agent_uploads"

    class Config:
        env_file = ".env"

settings = Settings()