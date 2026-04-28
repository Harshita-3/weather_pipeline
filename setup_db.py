import psycopg2
from dotenv import load_dotenv
import os

# Load credentials from .env file
load_dotenv()

def create_table():
    # Connect to PostgreSQL
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
    
    cursor = conn.cursor()
    
    # Create table if it doesn't exist
    create_table_query = """
    CREATE TABLE IF NOT EXISTS weather_raw (
        id              SERIAL PRIMARY KEY,
        city            VARCHAR(100),
        temperature     FLOAT,
        humidity        INT,
        wind_speed      FLOAT,
        weather_desc    VARCHAR(200),
        fetched_at      TIMESTAMP,           -- when WE fetched it
        recorded_at     TIMESTAMP,           -- when weather was actually recorded
        ingested_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP  -- when it hit the DB
    );
    """
    
    cursor.execute(create_table_query)
    conn.commit()
    
    print("✅ Table created successfully!")
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    create_table()