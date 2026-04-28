import requests
import json
import os
from datetime import datetime

# Cities we want to track (lat/lon for Indian cities)
CITIES = {
    "Delhi":     {"lat": 28.6139, "lon": 77.2090},
    "Mumbai":    {"lat": 19.0760, "lon": 72.8777},
    "Bengaluru": {"lat": 12.9716, "lon": 77.5946},
    "Gurugram":  {"lat": 28.4595, "lon": 77.0266},
    "Hyderabad": {"lat": 17.3850, "lon": 78.4867},
}

def fetch_weather(city_name, lat, lon):
    """
    Fetch current weather for a city from Open-Meteo API.
    Returns a dictionary of weather data, or None if request fails.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": [
            "temperature_2m",
            "relative_humidity_2m", 
            "wind_speed_10m",
            "weather_code"
        ],
        "timezone": "Asia/Kolkata"
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        
        # Check if request was successful
        response.raise_for_status()
        
        data = response.json()
        current = data["current"]
        
        # Structure the data we care about
        weather_record = {
            "city": city_name,
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "wind_speed": current["wind_speed_10m"],
            "weather_code": current["weather_code"],
            "fetched_at": datetime.now().isoformat(),
            "recorded_at": current["time"]
        }
        
        return weather_record
    
    except requests.exceptions.Timeout:
        print(f"❌ Timeout fetching data for {city_name}")
        return None
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching data for {city_name}: {e}")
        return None

def save_raw_file(records):
    """
    Save raw API response to a JSON file, partitioned by date.
    Folder structure: raw_data/2026/04/25/weather_14-00.json
    """
    now = datetime.now()
    
    # Create folder path like raw_data/2026/04/25/
    folder = f"raw_data/{now.strftime('%Y/%m/%d')}"
    os.makedirs(folder, exist_ok=True)
    
    # File name includes the hour so each run saves a new file
    filename = f"{folder}/weather_{now.strftime('%H-%M')}.json"
    
    with open(filename, "w") as f:
        json.dump(records, f, indent=2)
    
    print(f"✅ Raw file saved: {filename}")
    return filename

def extract():
    """
    Main extract function — fetches all cities and saves raw file.
    """
    print(f"\n🔄 Starting extraction at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    all_records = []
    
    for city_name, coords in CITIES.items():
        print(f"   Fetching weather for {city_name}...")
        record = fetch_weather(city_name, coords["lat"], coords["lon"])
        
        if record:
            all_records.append(record)
            print(f"   ✅ {city_name}: {record['temperature']}°C, Humidity: {record['humidity']}%")
        else:
            print(f"   ⚠️ Skipping {city_name} due to fetch error")
    
    if all_records:
        filepath = save_raw_file(all_records)
        return all_records, filepath
    else:
        print("❌ No data fetched. Check your internet connection.")
        return [], None

if __name__ == "__main__":
    records, filepath = extract()
    print(f"\n📦 Fetched {len(records)} cities")