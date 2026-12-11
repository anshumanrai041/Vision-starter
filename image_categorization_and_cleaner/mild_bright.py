
import cv2
import numpy as np
import matplotlib.pyplot as plt




def clean_mild_bright_image(image):

    # =========================================
    # STEP 1: MEDIAN DENOISING
    # =========================================

    median = cv2.medianBlur(image, 3)

    # =========================================
    # STEP 2: GAUSSIAN DENOISING
    # =========================================

    gaussian = cv2.GaussianBlur(
        median,
        (3, 3),
        sigmaX=1
    )

    # =========================================
    # STEP 3: CONTROLLED WEIGHTED FILTERING
    # =========================================

    filtered = cv2.addWeighted(
        median, 1.4,
        gaussian, -0.4,
        0
    )

    # =========================================
    # STEP 4: BLEND WITH ORIGINAL
    # =========================================

    result = cv2.addWeighted(
        image, 0.35,
        filtered, 0.65,
        0
    )

    # =========================================
    # STEP 5: GAMMA CORRECTION
    # =========================================

    gamma = 1.4

    lookup_table = np.array([
        ((i / 255.0) ** gamma) * 255
        for i in range(256)
    ]).clip(0, 255).astype(np.uint8)

    corrected = cv2.LUT(result, lookup_table)

    # =========================================
    # STEP 6: LAB COLOR SPACE
    # =========================================

    lab = cv2.cvtColor(
        corrected,
        cv2.COLOR_BGR2LAB
    )

    l, a, b = cv2.split(lab)

    # =========================================
    # STEP 7: CLAHE CONTRAST ENHANCEMENT
    # =========================================

    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    enhanced_l = clahe.apply(l)

    # =========================================
    # STEP 8: DETAIL ENHANCEMENT
    # =========================================

    smooth = cv2.GaussianBlur(
        enhanced_l,
        (0, 0),
        sigmaX=1.0
    )

    # Extract high-frequency details
    detail = cv2.subtract(
        enhanced_l,
        smooth
    )

    # Controlled detail enhancement
    sharpened_l = cv2.addWeighted(
        enhanced_l,
        1.0,
        detail,
        1.0,
        0
    )

    # =========================================
    # STEP 9: RECONSTRUCT COLOR IMAGE
    # =========================================

    final_lab = cv2.merge((
        sharpened_l,
        a,
        b
    ))

    final_result = cv2.cvtColor(
        final_lab,
        cv2.COLOR_LAB2BGR
    )

    # =========================================
    # STEP 10: DISPLAY
    # =========================================

    

    plt.figure(figsize=(15, 7))

    plt.subplot(1, 2, 1)
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title("Original Image(mild_bright)")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(cv2.cvtColor(final_result, cv2.COLOR_BGR2RGB))
    plt.title("Cleaned and Sharpened Image")
    plt.axis("off")

    plt.tight_layout()
    plt.show()

    return final_result
