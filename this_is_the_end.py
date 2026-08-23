import requests
import numpy as np
import cv2 as cv

camera_ip = "192.168.1.25"

url = f"http://{camera_ip}/capture"

response = requests.get(url)

print("Status:", response.status_code)
print("Received:", len(response.content), "bytes")

# Convert received JPEG bytes into an OpenCV image
image_array = np.frombuffer(response.content, np.uint8)
image = cv.imdecode(image_array, cv.IMREAD_COLOR)

cv.imshow("ESP32-CAM", image)

cv.waitKey(0)
cv.destroyAllWindows()
