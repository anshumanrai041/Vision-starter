
import cv2
import numpy as np

#loading image
#---------------------------
image = cv2.imread("week_2_learning\convolution_gaussianBlurr_cannyEdge\img2.jpg")
imagr=cv2.resize(image,(800,800))
if image is None:
    raise FileNotFoundError("Image not found!")


gray = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

#Gaussian blur
#---------------------------------
blurred = cv2.GaussianBlur(           #sigma controls how much Gaussian Blur is applied to the imge
    gray,
    (5, 5),
    sigmaX=1.4
)
#sobel Filter
#---------------------------
Gx = cv2.Sobel(
    blurred,
    cv2.CV_64F,
    1, 0,
    ksize=3
)

Gy = cv2.Sobel(
    blurred,
    cv2.CV_64F,
    0, 1,
    ksize=3
)
#calculate magnitude
#-----------------------------------
magnitude = cv2.magnitude(Gx, Gy)

# Convert magnitude into displayable 8-bit image
#----------------------------------------------------------
magnitude_display = cv2.normalize(
    magnitude,
    None,
    0, 255,
    cv2.NORM_MINMAX
)

magnitude_display = magnitude_display.astype(np.uint8)

#getting magnitude direction
#----------------------------------

direction = cv2.phase(
    Gx.astype(np.float32),
    Gy.astype(np.float32),
    angleInDegrees=True
)

#applying Canny Edge
#------------------------------
edges = cv2.Canny(
    blurred,
    threshold1=50,
    threshold2=150
)


cv2.imshow("Original Image", image)

cv2.imshow("Grayscale Image", gray)

cv2.imshow("Gaussian Blur", blurred)

cv2.imshow("Sobel Gx", cv2.convertScaleAbs(Gx))

cv2.imshow("Sobel Gy", cv2.convertScaleAbs(Gy))

cv2.imshow("Gradient Magnitude", magnitude_display)

cv2.imshow("Canny Edge Detection", edges)

cv2.imwrite("canny_output.jpg", edges)

cv2.waitKey(0)

cv2.destroyAllWindows()

print("Canny Edge Detection completed!")
