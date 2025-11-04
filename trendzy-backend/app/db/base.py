from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings

# Create Base class
Base = declarative_base()

# Database engine
engine = create_engine(settings.database_url)

# Session Local class for DB operations
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
