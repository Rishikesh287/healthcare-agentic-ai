from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from app.config.settings import settings



# create_engine() → Connects to SQLite.
engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})

# SessionLocal → Opens database sessions.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base → Creates a base class for our models to inherit from.
Base = declarative_base()




