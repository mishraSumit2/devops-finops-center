from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .config import get_settings

settings = get_settings()
# Use sync engine for simplicity; fallback to sqlite if postgres not available in tests
try:
    engine = create_engine(settings.database_url, pool_pre_ping=True)
except Exception:
    engine = create_engine("sqlite:///./finops.db", connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
