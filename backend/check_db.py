import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

database_url = os.environ["DATABASE_URL"]
engine = create_engine(database_url)

with engine.connect() as connection:
    result = connection.execute(text("SELECT current_database();"))

    print(result.scalar_one())
