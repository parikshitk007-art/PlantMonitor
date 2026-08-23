import cv2
import numpy as np

image = np.zeros((400, 400), dtype=np.uint8)

# Small circle
cv2.circle(image, (80, 80), 20, 255, -1)

# Large rectangle
cv2.rectangle(image, (150, 100), (350, 300), 255, -1)

# Tiny noise
cv2.circle(image, (50, 350), 3, 255, -1)

#cv2.imshow("Image", image)



contours, hierarchy = cv2.findContours(
image,
cv2.RETR_EXTERNAL,
cv2.CHAIN_APPROX_SIMPLE)
#print("len", len(contours))

for contour in contours:

    area = cv2.contourArea(contour)

    x, y, w, h = cv2.boundingRect(contour)

    print(
        "Area:", area,
        "x:", x,
        "y:", y,
        "width:", w,
        "height:", h
    )

