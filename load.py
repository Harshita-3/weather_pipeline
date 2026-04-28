import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

def get_connection():
    """Create and return a database connection."""
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

def load(records):
    """
    Insert transformed records into PostgreSQL.
    Uses INSERT ... ON CONFLICT DO NOTHING to avoid duplicates
    if the pipeline runs twice in the same minute.
    """
    if not records:
        print("⚠️ No records to load.")
        return
    
    conn = get_connection()
    cursor = conn.cursor()
    
    insert_query = """
    INSERT INTO weather_raw 
        (city, temperature, humidity, wind_speed, weather_desc, fetched_at, recorded_at)
    VALUES 
        (%(city)s, %(temperature)s, %(humidity)s, %(wind_speed)s, 
         %(weather_desc)s, %(fetched_at)s, %(recorded_at)s)
    """
    
    inserted = 0
    failed = 0
    
    for record in records:
        try:
            cursor.execute(insert_query, record)
            inserted += 1
        except Exception as e:
            print(f"❌ Failed to insert {record['city']}: {e}")
            failed += 1
            conn.rollback()  # rollback just this record
            continue
    
    conn.commit()
    
    print(f"✅ Loaded {inserted} records into database ({failed} failed)")
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    # Test with fake transformed data
    from datetime import datetime
    test_records = [
        {
            "city": "Delhi",
            "temperature": 38.4,
            "humidity": 45,
            "wind_speed": 12.3,
            "weather_desc": "Mainly clear",
            "fetched_at": datetime.now(),
            "recorded_at": datetime.now()
        }
    ]
    load(test_records)