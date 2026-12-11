# VisionEnhance AI
### Automated Image Quality Assessment and Enhancement Pipeline

---

## 1. Project Overview

**VisionEnhance AI** is a Python-based computer vision project designed to automatically assess image quality, categorize images based on brightness levels, and apply appropriate image enhancement techniques.

The system uses OpenCV-based image processing algorithms to analyze input images and select category-specific enhancement functions.

The primary objective is to improve image quality before feeding images into downstream computer vision models, such as YOLO-based person detection and object detection systems.

The project is particularly intended for challenging industrial environments, including oilfield and rig-site monitoring, where images may suffer from poor illumination, excessive brightness, and reduced visibility.

## 2. Key Features

- **Automated Image Loading:** Supports single images, multiple images, and directory-based inputs.
- **Brightness Analysis:** Evaluates image brightness using mean grayscale intensity.
- **Image Categorization:** Automatically classifies images into five brightness categories.
- **Adaptive Image Enhancement:** Applies dedicated enhancement functions according to the detected category.
- **Batch Processing:** Processes multiple images automatically.
- **Custom Output Directory:** Allows users to specify where enhanced images should be saved.
- **Modular Architecture:** Separates categorization, enhancement, and image-loading functionalities into individual Python modules.
- **Command-Line Interface:** Allows users to interact with the application without modifying source code.

## 3. Image Categorization

The system calculates the mean grayscale intensity of each input image and assigns it to one of five categories.

| Category | Mean Brightness |
|---|---:|
| Too Dark | ≤ 50 |
| Mild Dark | 51–90 |
| Normal | 91–160 |
| Mild Bright | 161–200 |
| Too Bright | > 200 |

The thresholds are configurable and can be adjusted based on the characteristics of the target dataset.

## 4. Image Enhancement Pipeline

The application follows a modular processing workflow:

1. Accept input images or directories.
2. Load images using OpenCV.
3. Analyze image brightness.
4. Categorize images based on predefined thresholds.
5. Select the corresponding enhancement function.
6. Apply image-processing operations.
7. Save the enhanced images in the specified output directory.

## 5. Project Structure

```text
VisionEnhance-AI/
│
├── image_loading.py
├── categorizing_images.py
│
├── too_dark.py
├── mild_dark.py
├── normal.py
├── mild_bright.py
├── too_bright.py
│
├── input_images/
│
├── output/
│
├── requirements.txt
└── README.md
```

### Module Description

| File | Responsibility |
|---|---|
| image_loading.py | Handles command-line arguments, image loading, processing, and saving. |
| categorizing_images.py | Analyzes brightness and assigns image categories. |
| too_dark.py | Enhancement function for extremely dark images. |
| mild_dark.py | Enhancement function for mildly dark images. |
| normal.py | Processing function for normal-brightness images. |
| mild_bright.py | Enhancement function for mildly bright images. |
| too_bright.py | Enhancement function for excessively bright images. |

## 6. Technologies Used

- Python
- OpenCV
- NumPy
- Argparse
- OS Module

---

# USER MANUAL

## 7. System Requirements

Before running the application, ensure that the following are available:

- Python 3.9 or later.
- pip package manager.
- Windows, Linux, or macOS.
- A terminal or command-line interface.

## 8. Installation Guide

### Step 1: Clone the Repository

Open your terminal and execute:

```bash
git clone <repository-url>
```



### Step 3: Create a Virtual Environment

```bash
python -m venv .env
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.env\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

If a requirements file is not available, install the dependencies manually:

```bash
pip install opencv-python numpy
```

---

## 9. How to Provide Input and Output

The application accepts input paths and an optional output directory through command-line arguments.

Users do not need to modify the Python source code to specify input or output locations.

### General Command Syntax

```bash
python image_loading.py <input_path> [additional_input_paths] --output <output_directory>
```

### Available Arguments

| Argument | Description | Required |
|---|---|---|
| input_path | Image file or directory path | Yes |
| additional_input_paths | Additional image paths | No |
| --output | Destination directory for processed images | No |

**Default Output:** If the user does not specify an output directory, the application automatically uses a folder named `output`.

### Example 1: Provide a Single Image

To process one image:

```bash
python image_loading.py "input_images/image1.jpg"
```

### Example 2: Provide Multiple Images

To process multiple images in one execution:

```bash
python image_loading.py "input_images/image1.jpg" "input_images/image2.png"
```

### Example 3: Provide an Entire Folder

To process all supported images inside a folder:

```bash
python image_loading.py "input_images"
```

The application automatically identifies and processes supported image files inside the specified directory.

### Example 4: Specify a Custom Output Directory

To save processed images in a custom folder:

```bash
python image_loading.py "input_images" --output "enhanced_images"
```

### Example 5: Provide Multiple Images and a Custom Output Directory

```bash
python image_loading.py "input_images/image1.jpg" "input_images/image2.png" --output "enhanced_images"
```

---

## 10. Supported Image Formats

The application currently supports the following image formats:

- `.jpg`
- `.jpeg`
- `.png`
- `.bmp`
- `.tiff`
- `.tif`

## 11. Output Directory

After processing, the application automatically creates the specified output directory if it does not already exist.

For example:

**Input Directory:**

```text
input_images/
│
├── image1.jpg
├── image2.png
├── image3.jpg
└── image4.png
```

**Output Directory:**

```text
enhanced_images/
│
├── image1.jpg
├── image2.png
├── image3.jpg
└── image4.png
```

The enhanced images retain their original filenames and are saved directly inside the selected output directory.

## 12. Execution Results

During execution, the application displays processing information in the terminal.

Example:

```text
MAIN FUNCTION STARTED

Total images found: 3

Image: image1.jpg
Category: Mild Dark
Mean brightness: 82.5
Progress: 1 / 3

Image: image2.png
Category: Normal
Mean brightness: 135.4
Progress: 2 / 3

Image: image3.jpg
Category: Too Bright
Mean brightness: 215.8
Progress: 3 / 3

MAIN FUNCTION COMPLETED
```

*Note: The values above are illustrative examples.*

## 13. Important Usage Notes

- Make sure the input image or directory exists before executing the application.
- Use quotation marks around paths containing spaces.
- The output directory is created automatically if it does not exist.
- Existing files with identical names in the output directory may be overwritten.
- Only supported image formats are processed.
- The current folder-processing implementation scans the specified directory directly and does not recursively scan nested directories.
- The output directory should preferably be different from the input directory.

## 14. Applications

- Industrial image preprocessing.
- Oilfield and rig-site visual monitoring.
- Image enhancement before person detection.
- Computer vision dataset preprocessing.
- Automated brightness correction.
- Image preparation for downstream object detection models.

## 15. Future Improvements

- Automated blur detection and classification.
- Noise-level estimation and adaptive denoising.
- Advanced image restoration techniques.
- Real-time image enhancement with adjustable parameters.
- Integration with YOLO-based person detection.
- Image quality evaluation using PSNR, SSIM, and other quality metrics.
- Processing latency optimization.
- Graphical user interface for image selection and enhancement.

## 16. Project Objective

The objective of VisionEnhance AI is to develop a modular and efficient image preprocessing pipeline that automatically evaluates image brightness, categorizes image conditions, and applies suitable enhancement techniques.

The enhanced images are intended to provide better-quality input for downstream computer vision applications, particularly person detection in challenging industrial environments.

---

**Developed using:** Python | OpenCV | NumPy | Computer Vision | Image Processing