from sqlalchemy.orm import sessionmaker,DeclarativeBase
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv("venv/.env")

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
print(DATABASE_URL)
class Base(DeclarativeBase):
    pass

Sessionlocal = sessionmaker(
    bind=engine,
    autoflush=False
)

def get_db():
    db=Sessionlocal()
    try :
        yield db
    finally:
        db.close()