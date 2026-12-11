
import cv2
import numpy as np
import matplotlib.pyplot as plt


# STEP 1: READ TWO IMAGES
# ==========================================

img1 = cv2.imread(r"week_2_learning\image_blending_laplacian_pyramid\photo1.jpg")
img2 = cv2.imread(r"week_2_learning\image_blending_laplacian_pyramid\photo2.jpg")

if img1 is None or img2 is None:
    raise ValueError("Image not found! Check image paths.")

# Resize both images to the same dimensions
img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))

height, width = img1.shape[:2]

print("Height:", height)
print("Width:", width)


# Convert images to float32
# Important for correct Laplacian subtraction
img1 = img1.astype(np.float32)
img2 = img2.astype(np.float32)



# STEP 2: CREATE MASK
# ==========================================

mask = np.tile(
    np.linspace(0, 1, width, dtype=np.float32),
    (height, 1)
)


# STEP 3: CREATE GAUSSIAN PYRAMID
# ==========================================

level = 5

def GaussianPyramid(image):

    gp = [image]

    for i in range(level):

        gp.append(cv2.pyrDown(gp[-1]))

    return gp


gp_of_image1 = GaussianPyramid(img1)
gp_of_image2 = GaussianPyramid(img2)
gp_of_mask = GaussianPyramid(mask)


# STEP 4: CREATE LAPLACIAN PYRAMID
# ==========================================

def LaplacianPyramid(gp):

    lp = []

    for i in range(len(gp) - 1):

        h, w = gp[i].shape[:2]

        expanded = cv2.pyrUp(
            gp[i + 1],
            dstsize=(w, h)
        )

        laplacian = gp[i] - expanded

        lp.append(laplacian)

    # Add smallest Gaussian level
    lp.append(gp[-1])

    return lp


lp1 = LaplacianPyramid(gp_of_image1)
lp2 = LaplacianPyramid(gp_of_image2)


# STEP 5: BLEND LAPLACIAN PYRAMIDS
# ==========================================

blended_pyramid = []

for i in range(len(lp1)):

    # Add third dimension to mask
    m = gp_of_mask[i][:, :, np.newaxis]#np.newaxis add new axis to the mask pyramids as it has nolt 2 dimention and laplacian has 3 dimention

    # Blend corresponding pyramid levels
    result = lp1[i] * (1 - m) + lp2[i] * m

    blended_pyramid.append(result)


# STEP 6: RECONSTRUCT FINAL IMAGE
# ==========================================

result = blended_pyramid[-1]

for i in range(level - 1, -1, -1):

    # Get current pyramid level dimensions
    h, w = blended_pyramid[i].shape[:2]

    # Expand smaller image
    result = cv2.pyrUp(result, dstsize=(w, h))

    # Add missing details
    result = result + blended_pyramid[i]




# STEP 7: CONVERT AND SAVE FINAL IMAGE
# ==========================================

result = np.clip(result, 0, 255)
result = result.astype(np.uint8)

cv2.imwrite("blended_result.jpg", result)



# STEP 8: DISPLAY ALL RESULTS
# ==========================================

plt.figure(figsize=(15, 8))

plt.subplot(2, 2, 1)
plt.imshow(cv2.cvtColor(img1.astype(np.uint8), cv2.COLOR_BGR2RGB))
plt.title("Image 1")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(cv2.cvtColor(img2.astype(np.uint8), cv2.COLOR_BGR2RGB))
plt.title("Image 2")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(mask, cmap="gray")
plt.title("Gradient Mask")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
plt.title("Final Blended Image")
plt.axis("off")

plt.tight_layout()
plt.show()

print("Image blending completed successfully!")
print("Final image saved as blended_result.jpg")
