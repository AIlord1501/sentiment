from pipeline.database.database_handler import DatabaseHandler
from pipeline.database.models import Base, Articles, create_engine

DATABASE_URL = "sqlite:///./data/your_database.db"
engine = create_engine(DATABASE_URL)

db_handler = DatabaseHandler()
db_handler.create_tables()

# Example insertion
db_handler.insert_articles(
    id=1,
    ticker="AAPL",
    source="Example Source",
    headline="Example Headline",
    content="Example Content",
    published_at="2025-09-27",
    fetched_at="2025-09-27"
)

articles = db_handler.get_all_articles()
for article in articles:
    print(article)
