import pathlib as path 
import argparse
import cv2
import os


# Import categorization function
from categorizing_images import categorize_brightness

# Import cleaning functions
from too_dark import clean_too_dark_image
from mild_dark import clean_mild_dark_image
from normal import clean_normal_image
from mild_bright import clean_mild_bright_image
from too_bright import clean_too_bright_image

# creating image extensions

image_extensions=(".jpg",'.jpeg',".bmp",".png",".tiff",".tif")

#creating argument parser function
#___________________________________________
def parse_arguments():
    parser=argparse.ArgumentParser(
        description="image categorization and cleaning pipeline"
    )

    parser.add_argument(
        "input",
        nargs="+",
        help="provide one image , list of image , or folder"
    )

    parser.add_argument(
        "--output",
        default="output",
        help="outputfolder for cleaned images"
    )

    return parser.parse_args()

#function to identify the input type
#____________________________________________________

def collect_image_paths(inputs):

    image_paths=[]

    for path in inputs:

        path=os.path.abspath(path)

        if os.path.isfile(path):

            if path.lower().endswith(image_extensions):

                image_paths.append(path)  

            else:
                print("unsupported file:",path)


    
        elif os.path.isdir(path):

            for filename in os.listdir(path): 
                if filename.lower().endswith(image_extensions):

                    full_path=os.path.join(path,filename)

                    image_paths.append(full_path)

        else:
             print("path does not exist:",path)



    return image_paths

#creating the image processing function 
#_____________________________________________________

def process_images(image_paths, output_folder):
    
   
    if not image_paths:
        print("No valid images found!")
        return

    os.makedirs(output_folder, exist_ok=True)

    total_images = len(image_paths)

    for index, image_path in enumerate(image_paths, start=1):

        image = cv2.imread(image_path)

        if image is None:
            print("Cannot load image:", image_path)
            continue

        filename = os.path.basename(image_path)

        # Categorize image
        result = categorize_brightness(image)
        # print("category of the image",category)
        category = result["category"]
        print("data type:",type(category))

        # Select cleaning function
        if category == "Too Dark":
            cleaned = clean_too_dark_image(image)

        elif category == "Mild Dark":
            cleaned = clean_mild_dark_image(image)

        elif category == "Normal":
            cleaned = clean_normal_image(image)

        elif category == "Mild Bright":
            cleaned = clean_mild_bright_image(image)

        elif category == "Too Bright":
            cleaned = clean_too_bright_image(image)

        else:
            print("Unknown category:", category)
            continue

        if cleaned is None:
            print("Cleaning failed:", filename)
            continue
    

        category_folder = os.path.join(output_folder, filename)

        os.makedirs(output_folder, exist_ok=True)

        output_path = os.path.join(output_folder, filename)

        success = cv2.imwrite(output_path, cleaned)

        if success:
            print("\nImage:", filename)
            print("Category:", category)
            print("Mean brightness:", result["mean_brightness"])
            print("Progress:", index, "/", total_images)

        else:
            print("Could not save:", filename)


def main():

    args = parse_arguments()

    image_paths = collect_image_paths(args.input)
    process_images(image_paths, args.output) 
if __name__ == "__main__":
    main()