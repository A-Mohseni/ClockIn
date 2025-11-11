from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import DATABASE_URL

# Configure database URL and connect_args based on database type
database_url = DATABASE_URL
if database_url.startswith("sqlite"):
    connect_args = {"check_same_thread": False}
elif database_url.startswith("mysql://"):
    # Replace mysql:// with mysql+pymysql:// for PyMySQL driver
    database_url = database_url.replace("mysql://", "mysql+pymysql://", 1)
    connect_args = {}
else:
    connect_args = {}

engine = create_engine(database_url, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()
