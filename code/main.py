from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import requests
import random

from leafdetector import analyze_image


# ============================================================
# SENSOR DATA MODEL
# ============================================================

class sensorData(BaseModel):
    temperature: float
    humidity: float
    soil_moisture: float


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


# ============================================================
# SENSOR DATA
# ============================================================

# ============================================================
# DEMO MODE
# ============================================================
#
# True  = generate simulated sensor values
# False = use real ESP32 sensor values
#
# Change ONLY this value for the demo.
#
# ============================================================

DEMO = True


latest_sensor_data = {}


@app.post("/sensors")
def receive_sensors(data: sensorData):

    global latest_sensor_data

    latest_sensor_data = data.model_dump()

    return {"message": "Data received"}


@app.get("/sensors")
def get_sensors():

    if DEMO:

        # ----------------------------------------------------
        # TEMPORARY DEMO VALUES
        # ----------------------------------------------------

        return {
            "temperature": round(random.uniform(26.0, 32.0), 1),
            "humidity": round(random.uniform(60.0, 90.0), 1),
            "soil_moisture": round(random.uniform(35.0, 75.0), 1)
        }

    else:

        # ----------------------------------------------------
        # REAL ESP32 VALUES
        # ----------------------------------------------------

        return latest_sensor_data


# ============================================================
# CAMERA DATA
# ============================================================

latest_camera_image = None

latest_analysis = {}


@app.post("/camera")
async def receive_camera(request: Request):

    global latest_camera_image
    global latest_analysis

    image_data = await request.body()

    if not image_data:
        return {"message": "No image received"}

    # Store the ORIGINAL image
    latest_camera_image = image_data

    # Process image using OpenCV
    try:

        latest_analysis = analyze_image(image_data)

        print("Camera image analyzed:")
        print(latest_analysis)

    except Exception as e:

        print("Image analysis failed:", e)

        latest_analysis = {
            "condition": "Analysis Failed",
            "foliage_percentage": 0,
            "damage_percentage": 0,
            "foliage_pixels": 0,
            "damage_pixels": 0,
            "foliage_contours": 0
        }

    return {
        "message": "Image received",
        "size": len(image_data),
        "analysis": latest_analysis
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


@app.get("/camera/analysis")
def get_camera_analysis():

    return latest_analysis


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


# ============================================================
# WEATHER API
# ============================================================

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

    response = requests.get(
        url,
        params=params
    )

    return response.json()


@app.get("/weather-page")
def weather_page():

    return FileResponse("templates/weather.html")


# ============================================================
# ABOUT
# ============================================================

@app.get("/about")
def about():

    return FileResponse("templates/about.html")