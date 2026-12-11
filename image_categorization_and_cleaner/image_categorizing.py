
import cv2
import numpy as np


def categorize_brightness(image):

    # STEP 1: Convert BGR to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # STEP 2: Calculate mean brightness
    mean_brightness = np.mean(gray)

    # STEP 3: Categorize image

    if mean_brightness <= 50:
        category = "too dark"

    elif mean_brightness <= 90:
        category = "mild dark"

    elif mean_brightness <= 160:
        category = "normal"

    elif mean_brightness <= 200:
        category = "mild bright"

    else:
        category = "too bright"

    return {
        "category": category,
        "mean_brightness": round(float(mean_brightness), 2)
    }
