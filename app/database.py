from sqlalchemy import create_engine
from sqlalchemy.orm  import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from .config import settings

# import psycopg

# conn_info = "dbname=***** user=***** password=***** host=***** port=****"

# try:
#     conn = psycopg.connect(conn_info)
#     cursor = conn.cursor()
#     print("Connectedd Sucessfully")       //This is for  Raw Sql command operations

# except Exception as e:
#     print(f"An error occurred: {e}")


SQLALCHEMY_DATABASE_URL = f'postgresql+psycopg://{settings.database_username}:{settings.
                database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=True)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
