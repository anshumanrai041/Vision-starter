
import cv2
import numpy as np


def categorize_brightness(image):

    # STEP 1: Convert BGR image into grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # STEP 2: Calculate mean brightness
    mean_brightness = np.mean(gray)

    # STEP 3: Categorize using mean brightness

    if mean_brightness <= 50:

        category = "Too Dark"

    elif mean_brightness <= 90:

        category = "Mild Dark"

    elif mean_brightness <= 160:

        category = "Normal"

    elif mean_brightness <= 200:

        category = "Mild Bright"

    else:

        category = "Too Bright"

    # STEP 4: Return results

    return {

        "category": category,

        "mean_brightness": round(float(mean_brightness), 2)

    }


