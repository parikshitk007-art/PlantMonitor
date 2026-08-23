import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 13.56,
    "longitude": 78.50,
    "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,weather_code"
}

response = requests.get(url, params=params)

print(response.status_code)
print(response.json())