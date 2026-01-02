from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """
    Centralized configuration management for the Trading System.
    
    Uses pydantic-settings to load configuration from environment variables
    or .env file. All settings have sensible defaults for local development.
    """
    
    # Database Configuration
    database_url: str = "sqlite:///./trading_system.db"
    db_pool_size: int = 10
    db_max_overflow: int = 20
    db_echo: bool = False
    
    # Kafka Configuration
    kafka_bootstrap_servers: str = "localhost:9092"
    kafka_topic_trades: str = "trades.irs"
    kafka_mock_mode: bool = True
    
    # Redis Configuration
    redis_url: str = "redis://localhost:6379"
    redis_mock_mode: bool = True
    
    # CAF (C++ Pricing Engine) Configuration
    caf_dll_path: str = "caf_pricing.dll"
    caf_mock_mode: bool = True
    
    # API Configuration
    allowed_origins: List[str] = ["http://localhost:5173"]
    api_host: str = "127.0.0.1"
    valuation_service_port: int = 8001
    booking_service_port: int = 8002
    
    # Logging Configuration
    log_level: str = "INFO"
    log_format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Security Configuration
    enable_cors: bool = True
    enable_authentication: bool = False  # TODO: Enable in production
    secret_key: str = "CHANGE_THIS_IN_PRODUCTION"
    
    # Environment
    environment: str = "development"  # development, staging, production
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Singleton instance
settings = Settings()


def is_production() -> bool:
    """Check if running in production environment."""
    return settings.environment.lower() == "production"


def is_development() -> bool:
    """Check if running in development environment."""
    return settings.environment.lower() == "development"
