
import cv2
import numpy as np
import matplotlib.pyplot as plt


def clean_too_dark_image(image):

    if image is None:
        raise ValueError("Input image is empty")

    # ==========================================
    # STEP 1: CONVERT TO LAB COLOR SPACE
    # ==========================================

    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

    L, A, B = cv2.split(lab)

    # ==========================================
    # STEP 2: CONTROLLED GAMMA CORRECTION
    # ==========================================

    # Brighten dark regions without directly
    # changing the color channels.

    gamma = 1.5

    gamma_table = np.array([
        ((i / 255.0) ** (1.0 / gamma)) * 255
        for i in range(256)
    ]).clip(0, 255).astype(np.uint8)

    bright_L = cv2.LUT(L, gamma_table)

    # ==========================================
    # STEP 3: LUMINANCE DENOISING
    # ==========================================

    # Remove noise while retaining structures.

    denoised_L = cv2.fastNlMeansDenoising(
        bright_L,
        None,
        h=15,
        templateWindowSize=7,
        searchWindowSize=21
    )

    # ==========================================
    # STEP 4: COLOR NOISE REDUCTION
    # ==========================================

    # Mild denoising of color channels.
    # This avoids unnecessary color artifacts.

    clean_A = cv2.fastNlMeansDenoising(
        A, None, h=5,
        templateWindowSize=7,
        searchWindowSize=21
    )

    clean_B = cv2.fastNlMeansDenoising(
        B, None, h=5,
        templateWindowSize=7,
        searchWindowSize=21
    )

    # ==========================================
    # STEP 5: BILATERAL EDGE-PRESERVING FILTER
    # ==========================================

    # Smooth background noise while preserving
    # important transitions.

    base = cv2.bilateralFilter(
        denoised_L,
        d=7,
        sigmaColor=30,
        sigmaSpace=7
    )

    # ==========================================
    # STEP 6: EXTRACT IMAGE DETAILS
    # ==========================================

    # Difference between original and smooth image
    # represents fine image details.

    detail = (
        denoised_L.astype(np.float32)
        - base.astype(np.float32)
    )

    # Ignore very small details that are likely
    # to be residual noise.

    detail[np.abs(detail) < 8] = 0

    # ==========================================
    # STEP 7: ADAPTIVE EDGE ENHANCEMENT
    # ==========================================

    gx = cv2.Sobel(
        denoised_L,
        cv2.CV_32F,
        1, 0,
        ksize=3
    )

    gy = cv2.Sobel(
        denoised_L,
        cv2.CV_32F,
        0, 1,
        ksize=3
    )

    gradient = cv2.magnitude(gx, gy)

    # Identify stronger structural transitions.

    edge_mask = np.clip(
        (gradient - 10) / 25,
        0,
        1
    )

    # Enhance details mainly around stronger edges.

    enhanced_L = (
        denoised_L.astype(np.float32)
        + 0.65 * detail * edge_mask
    )

    enhanced_L = np.clip(
        enhanced_L, 0, 255
    ).astype(np.uint8)

    # ==========================================
    # STEP 8: LOCAL CONTRAST ENHANCEMENT
    # ==========================================

    clahe = cv2.createCLAHE(
        clipLimit=2,
        tileGridSize=(16,16)
    )

    contrast_L = clahe.apply(enhanced_L)

    # Blend original and CLAHE output to prevent
    # excessive contrast and noise amplification.

    final_L = cv2.addWeighted(
        enhanced_L, 0.90,
        contrast_L, 0.40,
        0
    )

    # ==========================================
    # STEP 9: RECONSTRUCT COLOR IMAGE
    # ==========================================

    final_lab = cv2.merge((
        final_L,
        clean_A,
        clean_B
    ))

    result = cv2.cvtColor(
        final_lab,
        cv2.COLOR_LAB2BGR
    )

    # ==========================================
    # STEP 10: DISPLAY RESULTS
    # ==========================================

    plt.figure(figsize=(16, 8))

    plt.subplot(1, 2, 1)

    plt.imshow(
        cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    )

    plt.title("Original Image(too_dark)")
    plt.axis("off")

    plt.subplot(1, 2, 2)

    plt.imshow(
        cv2.cvtColor(result, cv2.COLOR_BGR2RGB)
    )

    plt.title("Enhanced Image")
    plt.axis("off")

    plt.tight_layout()
    plt.show()

    return result




