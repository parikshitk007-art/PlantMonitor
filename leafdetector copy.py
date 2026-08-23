import cv2 as cv
import numpy as np
import requests


# ============================================================
# 1. READ IMAGE
# ============================================================
camera_ip = "192.168.1.25"
url = f"http://{camera_ip}/capture"
response = requests.get(url)

image_array = np.frombuffer(response.content, np.uint8)

image = cv.imdecode(image_array, cv.IMREAD_COLOR)


# ============================================================
# 2. CONVERT BGR → HSV
# ============================================================

hsvimage = cv.cvtColor(image, cv.COLOR_BGR2HSV)


# ============================================================
# 3. FOLIAGE MASK
# ============================================================

lower_green = np.array([0, 35, 50])
upper_green = np.array([85, 255, 255])

foliage_mask = cv.inRange(
    hsvimage,
    lower_green,
    upper_green
)


# ============================================================
# 4. CLEAN FOLIAGE MASK
# ============================================================

kernel = np.ones((5, 5), np.uint8)

foliage_mask = cv.morphologyEx(
    foliage_mask,
    cv.MORPH_OPEN,
    kernel
)


# ============================================================
# 5. MEASURE TOTAL FOLIAGE
# ============================================================

foliage_pixels = cv.countNonZero(foliage_mask)

total_pixels = foliage_mask.shape[0] * foliage_mask.shape[1]

foliage_percentage = (
    foliage_pixels / total_pixels
) * 100

print("Foliage pixels:", foliage_pixels)
print("Foliage percentage:", foliage_percentage)


# ============================================================
# 6. DAMAGE MASK
# ============================================================

# Brown damage
lower_brown = np.array([5, 60, 80])
upper_brown = np.array([25, 255, 220])

brown_mask = cv.inRange(
    hsvimage,
    lower_brown,
    upper_brown
)


# Yellow damage
lower_yellow = np.array([20, 60, 80])
upper_yellow = np.array([40, 255, 255])

yellow_mask = cv.inRange(
    hsvimage,
    lower_yellow,
    upper_yellow
)


# Combine brown + yellow
damage_mask = cv.bitwise_or(
    brown_mask,
    yellow_mask
)


# ============================================================
# 7. ONLY COUNT DAMAGE INSIDE FOLIAGE
# ============================================================

damage_mask = cv.bitwise_and(
    damage_mask,
    foliage_mask
)


# ============================================================
# 8. CLEAN DAMAGE MASK
# ============================================================

damage_kernel = np.ones((3, 3), np.uint8)

damage_mask = cv.morphologyEx(
    damage_mask,
    cv.MORPH_OPEN,
    damage_kernel
)

damage_mask = cv.morphologyEx(
    damage_mask,
    cv.MORPH_CLOSE,
    damage_kernel
)


# ============================================================
# 9. MEASURE DAMAGE
# ============================================================

damage_pixels = cv.countNonZero(damage_mask)

damage_percentage = (
    damage_pixels / foliage_pixels
) * 100

print("Damage pixels:", damage_pixels)
print("Damage percentage:", damage_percentage)

damage_threshold = (10)
if (damage_percentage > damage_threshold):
    print("sprayyyy")

# ============================================================
# 10. FIND FOLIAGE CONTOURS
# ============================================================

contours, hierarchy = cv.findContours(
    foliage_mask,
    cv.RETR_EXTERNAL,
    cv.CHAIN_APPROX_SIMPLE
)

print("Total foliage contours:", len(contours))


# ============================================================
# 11. DRAW FOLIAGE CONTOURS
# ============================================================

output = image.copy()

cv.drawContours(
    output,
    contours,
    -1,
    (0, 0, 255),
    2
)


# ============================================================
# 12. DISPLAY
# ============================================================

cv.imshow("Original", image)
cv.imshow("Foliage Mask", foliage_mask)
cv.imshow("Damage Mask", damage_mask)
cv.imshow("Foliage Contours", output)

cv.waitKey(0)
cv.destroyAllWindows()