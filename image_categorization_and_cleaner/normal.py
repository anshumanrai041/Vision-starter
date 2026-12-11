
import cv2
import matplotlib.pyplot as plt


def clean_normal_image(image):

    # STEP 1: Light Non-Local Means Denoising
    nlm = cv2.fastNlMeansDenoisingColored(
        image, None, 5, 5, 7, 21
    )

    # STEP 2: Mild sharpening
    blurred = cv2.GaussianBlur(
        nlm, (0, 0), 0.8
    )

    sharpened = cv2.addWeighted(
        nlm, 1.1, blurred, -0.1, 0
    )

    plt.figure(figsize=(14,8))

    plt.subplot(1,2,1)
    plt.imshow(cv2.cvtColor(image,cv2.COLOR_BGR2RGB))
    plt.title("original image (normal + blurry)")
    plt.axis("off")

    plt.subplot(1,2,2)
    plt.imshow(cv2.cvtColor(sharpened,cv2.COLOR_BGR2RGB))
    plt.title("enhanced image")
    plt.axis("off")

    plt.tight_layout()
    plt.show(block=True)


    return sharpened
