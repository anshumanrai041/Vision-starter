
import cv2
import numpy as np
import matplotlib.pyplot as plt


def clean_too_bright_image(image):

    # STEP 1: Stronger brightness reduction
    gamma = 0.65

    table = np.array([
        ((i / 255.0) ** (1 / gamma)) * 255
        for i in range(256)
    ]).clip(0, 255).astype(np.uint8)

    corrected = cv2.LUT(image, table)

    # STEP 2: Denoising
    nlm = cv2.fastNlMeansDenoisingColored(
        corrected, None, 10, 10, 7, 21
    )

    # STEP 3: LAB conversion
    lab = cv2.cvtColor(nlm, cv2.COLOR_BGR2LAB)

    L, A, B = cv2.split(lab)

    # STEP 4: CLAHE
    clahe = cv2.createCLAHE(
        clipLimit=1.5,
        tileGridSize=(8, 8)
    )

    enhanced_L = clahe.apply(L)

    enhanced = cv2.merge((enhanced_L, A, B))

    result = cv2.cvtColor(
        enhanced, cv2.COLOR_LAB2BGR
    )

    plt.figure(figsize=(14,8))
    
    plt.subplot(1,2,1)
    plt.imshow(cv2.cvtColor(image,cv2.COLOR_BGR2RGB))
    plt.title("original image ( too bright)")
    plt.axis("off")
    
    plt.subplot(1,2,2)
    plt.imshow(cv2.cvtColor(result,cv2.COLOR_BGR2RGB))
    plt.title("enhanced image")
    plt.axis("off")
    
    plt.tight_layout()
    plt.show(block=True)
    

    return result
