from datetime import datetime

# Weather code to human description mapping (WMO standard)
WEATHER_DESCRIPTIONS = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Icy fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Heavy drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    80: "Slight showers",
    81: "Moderate showers",
    82: "Heavy showers",
    95: "Thunderstorm",
    99: "Thunderstorm with hail",
}

def transform(records):
    """
    Clean and enrich raw weather records.
    Returns list of transformed records ready for database.
    """
    transformed = []
    
    for record in records:
        
        # Skip records with missing critical fields
        if record.get("temperature") is None or record.get("city") is None:
            print(f"⚠️ Skipping incomplete record: {record}")
            continue
        
        # Map weather code to readable description
        weather_code = record.get("weather_code", -1)
        weather_desc = WEATHER_DESCRIPTIONS.get(weather_code, f"Unknown (code {weather_code})")
        
        # Parse timestamps
        try:
            recorded_at = datetime.fromisoformat(record["recorded_at"])
        except (ValueError, KeyError):
            recorded_at = None
        
        try:
            fetched_at = datetime.fromisoformat(record["fetched_at"])
        except (ValueError, KeyError):
            fetched_at = datetime.now()
        
        # Round values (API sometimes returns too many decimals)
        clean_record = {
            "city":         record["city"],
            "temperature":  round(record["temperature"], 1),
            "humidity":     int(record["humidity"]),
            "wind_speed":   round(record["wind_speed"], 1),
            "weather_desc": weather_desc,
            "fetched_at":   fetched_at,
            "recorded_at":  recorded_at,
        }
        
        transformed.append(clean_record)
    
    print(f"✅ Transformed {len(transformed)} records ({len(records) - len(transformed)} skipped)")
    return transformed

if __name__ == "__main__":
    # Test with fake data
    test_records = [
        {
            "city": "Delhi",
            "temperature": 38.4,
            "humidity": 45,
            "wind_speed": 12.3,
            "weather_code": 1,
            "fetched_at": "2026-04-25T14:00:00",
            "recorded_at": "2026-04-25T14:00:00"
        }
    ]
    result = transform(test_records)
    print(result)