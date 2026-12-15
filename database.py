

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.engine import URL

# PostgreSQL connection details
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="Aakash@123",  # Apna actual password yahan likho
    host="localhost",
    port=5432,
    database="bookvault_db"
)

# Database Engine
engine = create_engine(DATABASE_URL)

# Database Session
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

# Base class for models
Base = declarative_base()
