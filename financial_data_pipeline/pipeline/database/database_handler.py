import sqlite3
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base , Articles

DATABASE_URL = "sqlite:///./data/your_database.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

class DatabaseHandler:
    
    def __init__(self,db_name = "mydatabase.db"):
        self.db_name = db_name
        self.engine = create_engine(f"sqlite:///{self.db_name}",echo = True)
        self.session = sessionmaker(bind = self.engine)

    def create_tables(self):
        Base.metadata.create_all(self.engine)

    def insert_articles(self,id,ticker,source,headline,content,published_at,fetched_at):

        session = self.session()
        try:
            new_articles = Articles(id = id,ticker = ticker,soruce = source,headline = headline,content = content,published_at = published_at,fetched_at= fetched_at)
            session.add(new_articles)
            session.commit()
            print("article inserted")

        except Exception as e:
            print(f"Error inserting article: {e}")
            session.rollback()


        finally:
            session.close()

    def get_all_articles(self):
        session = self.session()
        try:
            articles = session.query(Articles).all()
            return articles
        except Exception as e:
            print(f"Error retrieving articles: {e}")
            return []
        finally:
            session.close()













