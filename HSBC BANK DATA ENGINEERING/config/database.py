import os 
from dotenv import load_dotenv 
from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL

#load environment variables
load_dotenv()

#read database configuration
DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT","3306"))
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

# create MYSQL connection URL using sqlalchemy.engine.URL.create() method

database_url=URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

#create sql alchemy database engine
engine = create_engine(database_url)

SessionLocal = sessionmaker(
    autocommit=False, 
    autoflush=False, 
    bind=engine
    )

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()