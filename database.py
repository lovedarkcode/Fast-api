from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
db_url="postgresql://postgres:Aditya%40123@localhost:5432/Aditya"
engine = create_engine(db_url)
sessionLocal = sessionmaker(autocommit=False,autoflush=False, bind=engine)

