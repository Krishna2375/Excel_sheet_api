from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:krishna2005@localhost:5432/login_api"
engine = create_engine(DATABASE_URL)
sessionlocal = sessionmaker(autocommit = False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db ():
    db = sessionlocal()
    try : 
        yield db
    finally : 
        db.close()