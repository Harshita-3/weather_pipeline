## Weather Pipeline — India City ETL

Hourly pipeline that ingests weather data for 5 Indian cities,
stores raw JSON files partitioned by date, and loads cleaned 
records into PostgreSQL.

**Stack:** Python, PostgreSQL, Open-Meteo API
**Key concepts:** ETL, error handling, idempotency, data partitioning

**Architecture:**
API → extract.py → raw_data/ (JSON) → transform.py → PostgreSQL
