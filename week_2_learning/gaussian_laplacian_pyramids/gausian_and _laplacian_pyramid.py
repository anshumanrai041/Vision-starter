import cv2
import matplotlib.pyplot as plt
img=cv2.imread("week_2_learning\gaussian_laplacian_pyramids\img2.jpg")


if img is None:
    print("image is empty , provide image or correct path")

g1=cv2.pyrDown(img)
g2=cv2.pyrDown(g1)
g3=cv2.pyrDown(g2)
g4=cv2.pyrDown(g3)

expanded=cv2.pyrUp(g4)
expanded_resized=cv2.resize(expanded,(g3.shape[1],g3.shape[0]))#changes the shape of expanded accordinh to the g1

loss=cv2.subtract(g3, expanded_resized)

plt.subplot(2,3,1)
plt.imshow(img)
plt.title("original image")

plt.subplot(2,3,2)
plt.imshow(g1)
plt.title("level1")

plt.subplot(2,3,3)
plt.imshow(g2)
plt.title("level2")

plt.subplot(2,3,4)
plt.imshow(g3)
plt.title("level3")

plt.show()

# cv2.imshow("original image",img)
# cv2.imshow("level 1",g1)
# cv2.imshow("level 2",g2)
# cv2.imshow("level 3",g3)
# cv2.imshow("level 4",g4)
# cv2.imshow("laplacian pyramid showing loss in image deta",loss)
cv2.waitKey(0)
cv2.destroyAllWindows()