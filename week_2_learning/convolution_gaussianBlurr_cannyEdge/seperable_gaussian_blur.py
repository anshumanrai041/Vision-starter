import numpy as np
from convolution_2D import convolution_2d


# image=np.array([
#     [10,20,30],
#     [40,50,60],
#     [70,80,90]
# ], dtype=np.float64)

# kernel=np.ones((3,3)) /9

# output=convolution_2d(image,kernel)

# print("original image")
# print(image)

# print("convolution output")
# print(output)

def gaussian_kernel(size=5,sigma=1.0):
    centre=size//2
    x=np.arange(-centre, centre +1)

    Kernel=np.exp(-(x**2)/(2*sigma**2))

    kernel=kernel/np.sum(kernel)

    return kernel


def seperable_gaussian_blur(image , size=5 , sigma=1.0)
