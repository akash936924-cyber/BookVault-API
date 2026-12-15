
# SQLAlchemy - ORM (Object Relational Mapping)
# SQLAlchemy Python aur Database ke beech communication karne mein help karta hai.

# create_engine: Database connection establish karne ke liye
from sqlalchemy import create_engine

# sessionmaker: Database operations perform karne ke liye session create karta hai
from sqlalchemy.orm import sessionmaker

# declarative_base: Database tables create karne ke liye Base class provide karta hai
from sqlalchemy.ext.declarative import declarative_base


# SQLite Database ka URL
# ./ ka matlab current project directory
# todos.db hamari database file ka naam hai
SQLALCHEMY_DATABASE_URL = "sqlite:///./todos.db"


# Database Engine create kar rahe hain
# Engine database ke saath connection manage karta hai
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,

    # SQLite ko multiple threads se access karne ki permission deta hai
    connect_args={"check_same_thread": False}
)


# SessionLocal ek session factory hai
# Iska use database ke saath CRUD operations perform karne ke liye hota hai
SessionLocal = sessionmaker(
    autoflush=False,    # Automatically pending changes flush nahi honge
    autocommit=False,   # Changes automatically commit nahi honge
    bind=engine         # Session ko database engine se connect karta hai
)


# Base class create kar rahe hain
# Aage isi Base class ko inherit karke database models/tables banayenge
Base = declarative_base()
