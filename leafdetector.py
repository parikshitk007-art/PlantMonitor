import cv2 as cv
import numpy as np


def analyze_image(image_bytes):

    # ============================================================
    # 1. DECODE IMAGE
    # ============================================================

    image_array = np.frombuffer(image_bytes, np.uint8)

    image = cv.imdecode(image_array, cv.IMREAD_COLOR)

    if image is None:
        raise ValueError("Could not decode image")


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

    if foliage_pixels > 0:
        damage_percentage = (
            damage_pixels / foliage_pixels
        ) * 100
    else:
        damage_percentage = 0


    # ============================================================
    # 10. FIND FOLIAGE CONTOURS
    # ============================================================

    contours, hierarchy = cv.findContours(
        foliage_mask,
        cv.RETR_EXTERNAL,
        cv.CHAIN_APPROX_SIMPLE
    )


    # ============================================================
    # 11. PLANT CONDITION
    # ============================================================

    damage_threshold = 10

    if damage_percentage > damage_threshold:
        condition = "Needs Attention"
    else:
        condition = "Healthy"


    # ============================================================
    # 12. RETURN RESULTS
    # ============================================================

    return {
        "condition": condition,
        "foliage_percentage": round(foliage_percentage, 2),
        "damage_percentage": round(damage_percentage, 2),
        "foliage_pixels": foliage_pixels,
        "damage_pixels": damage_pixels,
        "foliage_contours": len(contours)
    }