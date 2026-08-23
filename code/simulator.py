import requests
import time
import random

while True:

    data = {
        "temperature": round(random.uniform(25, 32), 1),
        "humidity": round(random.uniform(50, 80), 1),
        "soil_moisture": round(random.uniform(30, 70), 1)
    }

    response = requests.post(
        "http://127.0.0.1:8000/sensors",
        json=data
    )

    print(data)

    time.sleep(3)