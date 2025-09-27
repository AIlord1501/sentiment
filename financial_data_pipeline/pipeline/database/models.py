from sqlalchemy import create_engine,Column,Integer,String 
from sqlalchemy.orm import declarative_base,sessionmaker

Base = declarative_base()

class Articles(Base):

    __tablename__ = 'articles'

    id = Column(Integer,primary_key = True)
    ticker = Column(String,unique = True,nullable = False)
    soruce = Column(String,nullable = False)
    headline = Column(String,nullable = False)
    content = Column(String,unique= True,nullable = False)
    published_at = Column(String,unique= True,nullable = False)

    fetched_at = Column(String,unique= True,nullable = False)


    def __repr__(self):
        return f'<Articles(ticker={self.ticker}, headline={self.headline}, published_at={self.published_at})>'



    

