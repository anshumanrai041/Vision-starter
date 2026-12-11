
import cv2
import os
import matplotlib.pyplot as plt

# Create output directory
os.makedirs("outputs", exist_ok=True)

# Load two overlapping images
img1 = cv2.imread("images/image1.jpg")
img2 = cv2.imread("images/image2.jpg")

if img1 is None or img2 is None:
    raise FileNotFoundError("Images not found!")

# Create OpenCV Stitcher
stitcher = cv2.Stitcher_create(
    cv2.Stitcher_PANORAMA
)

# Stitch images
status, panorama = stitcher.stitch([img1, img2])

# Check stitching status
if status == cv2.Stitcher_OK:

    print("Panorama created successfully!")

    # Save panorama
    cv2.imwrite(
        "outputs/panorama.jpg",
        panorama
    )

    # Display result
    panorama_rgb = cv2.cvtColor(
        panorama,
        cv2.COLOR_BGR2RGB
    )

    plt.figure(figsize=(15, 7))
    plt.imshow(panorama_rgb)
    plt.title("Final Panorama")
    plt.axis("off")
    plt.show()

else:
    print("Stitching failed!")
    print("Error code:", status)
