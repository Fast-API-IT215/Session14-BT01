from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Định dạng: mysql+pymysql://username:password@host:port/db_name
DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/product_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency để các endpoint lấy DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()