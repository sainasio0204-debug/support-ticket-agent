
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load database settings from the .env file
load_dotenv()

# Read the PostgreSQL connection URL
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing from your .env file")

# Create the database connection
engine = create_engine(DATABASE_URL)

# Test the connection
try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database(), version()")
        )
        database_name, version = result.fetchone()

        print("PostgreSQL connection successful!")
        print("Database:", database_name)
        print("Version:", version)

except Exception as error:
    print("Connection failed.")
    print("Error:", error)

finally:
    engine.dispose()
