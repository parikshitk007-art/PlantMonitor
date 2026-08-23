from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import requests

class sensorData(BaseModel):
    temperature: float
    humidity: float
    soil_moisture: float
app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

latest_sensor_data = {}


@app.get("/")
def home():
    return FileResponse("templates/index.html")


@app.post("/sensors")
def receive_sensors(data: sensorData):
    global latest_sensor_data
    latest_sensor_data = data.model_dump()

    return {"message": "Data received"}


@app.get("/sensors")
def get_sensors():
    return latest_sensor_data


@app.get("/health")
def get_health():
    return {
        "status": "Healthy",
        "confidence": 92
    }


@app.get("/analysis")
def analysis():
    return FileResponse("templates/analysis.html"
)



@app.get("/weather")
def get_weather():

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
    "latitude": 13.56,
    "longitude": 78.50,
    "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,weather_code",
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,weather_code",
    "timezone": "auto"
}
    
    response = requests.get(url, params=params)

    return response.json()


@app.get("/weather-page")
def weather_page():
    return FileResponse("templates/weather.html")

@app.get("/about")
def about():
    return FileResponse("templates/about.html")