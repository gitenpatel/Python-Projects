import requests

# Open-Meteo - free, no API key needed
url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 51.5074,
          "longitude": -0.1278,
          "current": ["temperature_2m", "relative_humidity_2m", "apparent_temperature", "precipitation","wind_speed_10m","weather_code"],
          "daily": ["uv_index_max"],
          "timezone": "Europe/London",
          "forecast_days": 1}

response = requests.get(url, params=params)
data = response.json()
current = data["current"]

# Weather code descriptions
def describe_weather(code):
    if code == 0: return "Clear sky"
    elif code in [1,2,3]: return "Partly Cloudy"
    elif code in [45,48]: return "Foggy"
    elif code in [51,53,55]: return "Drizzle"
    elif code in [61,63,65]: return "Rain"
    elif code in [71,73,75]: return "Snow"
    elif code in [80,81.82]: return "Rain Showers"
    elif code in [95,96,99]: return "Thunderstorm"
    else: return f"Code {code}"

print("--- London Weather Today ---")
print(f"Condition: {describe_weather(current['weather_code'])}")
print(f"Temperature: {current['temperature_2m']}°C (feels like {current['apparent_temperature']}°C)")
print(f"Humidity: {current['relative_humidity_2m']}%")
print(f"Precipitation: {current['precipitation']} mm")
print(f"Wind speed: {current['wind_speed_10m']} km/h")
print(f"UV Index: {data['daily']['uv_index_max'][0]}")

# Pollen - seperate API (also free, no key)
pollen_url = "https://air-quality-api.open-meteo.com/v1/air-quality"
pollen_params = {"latitude": 51.5074,
                 "longitude": -0.1278,
                 "current": ["alder_pollen", "birch_pollen", "grass_pollen", "mugwort_pollen"],
                 "timezone": "Europe/London"
                 }

pollen_response = requests.get(pollen_url, params=pollen_params)
pollen_data = pollen_response.json()
print(pollen_data)
pollen = pollen_data["current"]

print("\n--- Pollen Levels ---")
print(f"Alder: {pollen['alder_pollen']} grains/m³")
print(f"Birch:  {pollen['birch_pollen']} grains/m³")
print(f"Grass: {pollen['grass_pollen']} grains/m³")
print(f"Mugwort: {pollen['mugwort_pollen']} grains/m³")