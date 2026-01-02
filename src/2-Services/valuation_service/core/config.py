from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Valuation Service"
    CAF_DLL_PATH: str = "src/2-Services/valuation-service/lib/caf_pricing.dll"
    DATABASE_URL: str = "sqlite:///./trading_system.db"
    REDIS_URL: str = "redis://localhost:6379"

    class Config:
        case_sensitive = True

settings = Settings()
