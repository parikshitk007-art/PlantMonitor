from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import requests


class sensorData(BaseModel):
    temperature: float
    humidity: float
    soil_moisture: float


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


# ============================================================
# SENSOR DATA
# ============================================================

latest_sensor_data = {}


@app.post("/sensors")
def receive_sensors(data: sensorData):
    global latest_sensor_data

    latest_sensor_data = data.model_dump()

    return {"message": "Data received"}


@app.get("/sensors")
def get_sensors():
    return latest_sensor_data


# ============================================================
# CAMERA DATA
# ============================================================

latest_camera_image = None


@app.post("/camera")
async def receive_camera(request: Request):
    global latest_camera_image

    image_data = await request.body()

    if not image_data:
        return {"message": "No image received"}

    latest_camera_image = image_data

    return {
        "message": "Image received",
        "size": len(image_data)
    }


@app.get("/camera/latest")
def get_latest_camera_image():

    if latest_camera_image is None:
        return Response(
            content=b"",
            status_code=404
        )

    return Response(
        content=latest_camera_image,
        media_type="image/jpeg"
    )


# ============================================================
# PAGES
# ============================================================

@app.get("/")
def home():
    return FileResponse("templates/index.html")


@app.get("/health")
def get_health():
    return {
        "status": "Healthy",
        "confidence": 92
    }


@app.get("/analysis")
def analysis():
    return FileResponse("templates/analysis.html")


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