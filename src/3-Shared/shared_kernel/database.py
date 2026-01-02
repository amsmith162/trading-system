from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from shared_kernel.config import settings
import logging

logger = logging.getLogger(__name__)

# Use database URL from settings
DATABASE_URL = settings.database_url

logger.info(f"Connecting to database: {DATABASE_URL.split('@')[-1] if '@' in DATABASE_URL else DATABASE_URL}")

# Create engine with proper connection pooling
engine_kwargs = {
    "pool_pre_ping": True,  # Verify connections before use
    "echo": settings.db_echo,  # SQL logging for debugging
}

# Add SQLite-specific settings
if "sqlite" in DATABASE_URL:
    engine_kwargs["connect_args"] = {"check_same_thread": False}
else:
    # PostgreSQL/MySQL connection pool settings
    engine_kwargs["pool_size"] = settings.db_pool_size
    engine_kwargs["max_overflow"] = settings.db_max_overflow

engine = create_engine(DATABASE_URL, **engine_kwargs)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """
    Dependency injection for database sessions.
    
    Yields a database session and ensures it's properly closed
    after use, even if an exception occurs.
    """
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        logger.error(f"Database session error: {e}")
        db.rollback()
        raise
    finally:
        db.close()
