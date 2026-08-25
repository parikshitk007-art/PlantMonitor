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
# DEMO SWITCHES
# ============================================================

# True  = simulated sensor values
# False = real ESP32 sensor values

DEMO = True


# True  = use demo_plant.png
# False = use ESP32-CAM

CAMERA_DEMO = True


# True  = use demo weather data
# False = use Open-Meteo API

WEATHER_DEMO = True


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

    if DEMO:

        return {
            "temperature": round(random.uniform(26.0, 32.0), 1),
            "humidity": round(random.uniform(60.0, 90.0), 1),
            "soil_moisture": round(random.uniform(35.0, 75.0), 1)
        }

    else:

        return latest_sensor_data


# ============================================================
# CAMERA DATA
# ============================================================

latest_camera_image = None
latest_analysis = {}


# ============================================================
# LOAD DEMO CAMERA IMAGE
# ============================================================

def load_demo_camera():

    global latest_camera_image
    global latest_analysis

    try:

        with open("demo_plant.png", "rb") as image_file:
            image_data = image_file.read()

        latest_camera_image = image_data

        latest_analysis = analyze_image(image_data)

        print("===================================")
        print("DEMO CAMERA IMAGE LOADED")
        print("Image size:", len(image_data), "bytes")
        print("Analysis:", latest_analysis)
        print("===================================")

        return True

    except Exception as e:

        print("Demo camera image failed:", e)

        latest_camera_image = None

        latest_analysis = {
            "condition": "Analysis Failed",
            "foliage_percentage": 0,
            "damage_percentage": 0,
            "foliage_pixels": 0,
            "damage_pixels": 0,
            "foliage_contours": 0
        }

        return False


# ============================================================
# RECEIVE ESP32-CAM IMAGE
# ============================================================

@app.post("/camera")
async def receive_camera(request: Request):

    global latest_camera_image
    global latest_analysis

    # CAMERA DEMO MODE
    if CAMERA_DEMO:

        load_demo_camera()

        return {
            "message": "Camera demo mode active",
            "analysis": latest_analysis
        }

    # REAL ESP32-CAM MODE

    image_data = await request.body()

    if not image_data:

        return {
            "message": "No image received"
        }

    latest_camera_image = image_data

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


# ============================================================
# LATEST CAMERA IMAGE
# ============================================================

@app.get("/camera/latest")
def get_latest_camera_image():

    if CAMERA_DEMO:

        if latest_camera_image is None:
            load_demo_camera()

    if latest_camera_image is None:

        return Response(
            content=b"",
            status_code=404
        )

    return Response(
        content=latest_camera_image,
        media_type="image/png" if CAMERA_DEMO else "image/jpeg"
    )


# ============================================================
# CAMERA ANALYSIS
# ============================================================

@app.get("/camera/analysis")
def get_camera_analysis():

    if CAMERA_DEMO:

        if not latest_analysis:
            load_demo_camera()

    return latest_analysis


# ============================================================
# PAGES
# ============================================================

@app.get("/")
def home():

    return FileResponse(
        "templates/index.html"
    )


@app.get("/health")
def get_health():

    return {
        "status": "Healthy",
        "confidence": 92
    }


@app.get("/analysis")
def analysis():

    return FileResponse(
        "templates/analysis.html"
    )


# ============================================================
# WEATHER API
# ============================================================

@app.get("/weather")
def get_weather():

    # ========================================================
    # WEATHER DEMO MODE
    # ========================================================

    if WEATHER_DEMO:

        return {

            "current": {

                "temperature_2m": 29.4,

                "relative_humidity_2m": 72,

                "precipitation": 0.0,

                "wind_speed_10m": 11.8,

                "weather_code": 2
            },

            "daily": {

                "time": [
                    "2026-08-25",
                    "2026-08-26",
                    "2026-08-27",
                    "2026-08-28",
                    "2026-08-29"
                ],

                "temperature_2m_max": [
                    31.8,
                    32.4,
                    30.9,
                    29.7,
                    31.2
                ],

                "temperature_2m_min": [
                    23.4,
                    23.8,
                    23.1,
                    22.7,
                    23.3
                ],

                "precipitation_sum": [
                    0.0,
                    1.4,
                    4.8,
                    7.2,
                    0.8
                ],

                "weather_code": [
                    2,
                    3,
                    61,
                    63,
                    2
                ]
            }
        }

    # ========================================================
    # REAL OPEN-METEO MODE
    # ========================================================

    else:

        url = "https://api.open-meteo.com/v1/forecast"

        params = {

            "latitude": 13.56,

            "longitude": 78.50,

            "current":
                "temperature_2m,"
                "relative_humidity_2m,"
                "precipitation,"
                "wind_speed_10m,"
                "weather_code",

            "daily":
                "temperature_2m_max,"
                "temperature_2m_min,"
                "precipitation_sum,"
                "weather_code",

            "timezone": "auto"
        }

        response = requests.get(
            url,
            params=params
        )

        return response.json()


# ============================================================
# WEATHER PAGE
# ============================================================

@app.get("/weather-page")
def weather_page():

    return FileResponse(
        "templates/weather.html"
    )


# ============================================================
# ABOUT
# ============================================================

@app.get("/about")
def about():

    return FileResponse(
        "templates/about.html"
    )