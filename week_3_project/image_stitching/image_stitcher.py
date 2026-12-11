
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os



#  CREATE OUTPUT DIRECTORY
# ==========================================

os.makedirs("outputs", exist_ok=True)

img1 = cv2.imread("week_3_project/image_stitching/images/img1.jpg")
img2 = cv2.imread("week_3_project/image_stitching/images/img2.jpg")

if img1 is None or img2 is None:
    raise FileNotFoundError("Images not found!")

print("Image 1:", img1.shape)
print("Image 2:", img2.shape)



#  CONVERT TO GRAYSCALE
# ==========================================

gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)



# SIFT FEATURE DETECTION
# ==========================================

sift = cv2.SIFT_create(nfeatures=5000)

kp1, des1 = sift.detectAndCompute(gray1, None)
kp2, des2 = sift.detectAndCompute(gray2, None)

print("\nKeypoints in Image 1:", len(kp1))
print("Keypoints in Image 2:", len(kp2))

if des1 is None or des2 is None:
    raise RuntimeError("Could not extract enough descriptors.")


# BRUTE FORCE MATCHING
# ==========================================

bf = cv2.BFMatcher(cv2.NORM_L2)

matches = bf.knnMatch(
    des1,
    des2,
    k=2
)

print("\nTotal descriptor match groups:", len(matches))



#LOWE'S RATIO TEST
# =======================================

good_matches = []

ratio = 0.75

for pair in matches:

    if len(pair) < 2:
        continue

    m, n = pair

    if m.distance < ratio * n.distance:
        good_matches.append(m)
print("good matches=",len(good_matches))

match_img=cv2.drawMatches(img1,kp1,img2,kp2,good_matches,None,flags=cv2.DrawMatchesFlags_DRAW_RICH_KEYPOINTS)

cv2.imwrite("outputs/bf_matches.jpg",match_img)

#homography using RANSAC

pts1=np.float32([
    kp1[m.queryIdx].pt for m in good_matches      #queryIdexindex of matched descriptor in the first image
    ]).reshape(-1,1,2)                             #The feature at index 25 in the first 
                                                   #image matches the feature at index 48 in the second image.
                                                   #pt returns the pixel cordinate of that keypoint

pts2 = np.float32([
    kp2[m.trainIdx].pt for m in good_matches
     ]).reshape(-1, 1, 2)

H ,mask=cv2.findHomography(pts2,pts1,cv2.RANSAC,0.5)

if H is None or mask is None:
    raise RuntimeError("Homography failed")

inliers=mask.ravel().astype(bool)

print("\nRANSAC inliers:", np.count_nonzero(inliers))
print("RANSAC outliers:", len(good_matches) - np.count_nonzero(inliers))
print("Inlier ratio:", np.mean(inliers) * 100, "%")

inlier_matches = [
    m for m, keep in zip(good_matches, inliers) if keep
]

inlier_img = cv2.drawMatches(
    img1,
    kp1,
    img2,
    kp2,
    inlier_matches,
    None,
    flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
)

cv2.imwrite("outputs/bf_inliers.jpg", inlier_img)

#panorama dimentions
#============================

h1, w1 = img1.shape[:2]
h2, w2 = img2.shape[:2]

corners1 = np.float32([
    [0, 0],
    [w1, 0],
    [w1, h1],
    [0, h1]
]).reshape(-1, 1, 2)

corners2 = np.float32([
    [0, 0],
    [w2, 0],
    [w2, h2],
    [0, h2]
]).reshape(-1, 1, 2)

transformed_corners2 = cv2.perspectiveTransform(
    corners2,
    H
)

all_corners = np.concatenate(
    (corners1, transformed_corners2),
    axis=0
)

[x_min, y_min] = np.floor(
    all_corners.min(axis=0).ravel()
).astype(int)

[x_max, y_max] = np.ceil(
    all_corners.max(axis=0).ravel()
).astype(int)

canvas_width = x_max - x_min
canvas_height = y_max - y_min

if canvas_width <= 0 or canvas_height <= 0:
    raise RuntimeError("Invalid panorama dimensions.")

if canvas_width * canvas_height > 100_000_000:
    raise RuntimeError("Panorama canvas is too large.")

#transition matrix
#=========================
T = np.array([
    [1, 0, -x_min],
    [0, 1, -y_min],
    [0, 0, 1]
], dtype=np.float64)


# ==========================================
# STEP 12: WARP IMAGE 2
# ==========================================

warped_img2 = cv2.warpPerspective(
    img2,
    T @ H,
    (canvas_width, canvas_height)
)


# ==========================================
# STEP 13: PLACE IMAGE 1 ON CANVAS
# ==========================================

canvas1 = np.zeros(
    (canvas_height, canvas_width, 3),
    dtype=np.uint8
)

offset_x = -x_min
offset_y = -y_min

canvas1[
    offset_y:offset_y + h1,
    offset_x:offset_x + w1
] = img1


# ==========================================
# STEP 14: CREATE VALID PIXEL MASKS
# ==========================================

mask1 = np.zeros(
    (canvas_height, canvas_width),
    dtype=np.uint8
)

mask1[
    offset_y:offset_y + h1,
    offset_x:offset_x + w1
] = 255

original_mask2 = np.full(
    (h2, w2),
    255,
    dtype=np.uint8
)

mask2 = cv2.warpPerspective(
    original_mask2,
    T @ H,
    (canvas_width, canvas_height)
)


# ==========================================
# STEP 15: FEATHER BLENDING
# ==========================================

distance1 = cv2.distanceTransform(
    mask1,
    cv2.DIST_L2,
    3
)

distance2 = cv2.distanceTransform(
    mask2,
    cv2.DIST_L2,
    3
)

total_distance = distance1 + distance2

weight1 = np.divide(
    distance1,
    total_distance,
    out=np.zeros_like(distance1),
    where=total_distance > 0
)

weight2 = np.divide(
    distance2,
    total_distance,
    out=np.zeros_like(distance2),
    where=total_distance > 0
)

weight1 = weight1[:, :, None]
weight2 = weight2[:, :, None]

panorama = (
    canvas1.astype(np.float32) * weight1 +
    warped_img2.astype(np.float32) * weight2
)

panorama = np.clip(
    panorama,
    0,
    255
).astype(np.uint8)


# ==========================================
# STEP 16: REMOVE EMPTY BLACK BORDERS
# ==========================================

combined_mask = cv2.bitwise_or(
    mask1,
    mask2
)

x, y, w, h = cv2.boundingRect(combined_mask)

panorama = panorama[
    y:y+h,
    x:x+w
]


# ==========================================
# STEP 17: SAVE FINAL PANORAMA
# ==========================================

cv2.imwrite(
    "outputs/final_panorama.jpg",
    panorama
)

print("\nPanorama successfully created!")


# ==========================================
# STEP 18: DISPLAY RESULTS
# ==========================================

def display(title, image):

    image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )

    plt.figure(figsize=(14, 7))
    plt.imshow(image)
    plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.show()


display("Image 1", img1)
display("Image 2", img2)
display("BFMatcher Good Matches", match_img)
display("RANSAC Inlier Matches", inlier_img)
display("Final Panorama", panorama)
