import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv('DATABASE_URL')

if DATABASE_URL is None:
    raise RuntimeError('Please set DATABASE_URL in .env')

# Use SQLAlchemy engine (synchronous)
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    # create tables
    from .models import Base
    Base.metadata.create_all(bind=engine)
