
import numpy as np

# Input image
image = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
])

# 2x2 Kernel
kernel = np.array([
    [1, 0],
    [0, -1]
])

# Get image dimensions
image_height, image_width = image.shape

# Get kernel dimensions
kernel_height, kernel_width = kernel.shape

# Calculate output dimensions
output_height = image_height - kernel_height + 1
output_width = image_width - kernel_width + 1

# Create output matrix
output = np.zeros((output_height, output_width))

# Perform 2D convolution
for i in range(output_height):
    for j in range(output_width):

        total = 0

        for m in range(kernel_height):
            for n in range(kernel_width):

                total += (
                    image[i + m, j + n] *
                    kernel[m, n]
                )

        output[i, j] = total

print(output)
