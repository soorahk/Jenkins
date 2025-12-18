from PIL import Image, ImageFilter, ImageOps
import os
from pathlib import Path

def find_the_image(file_name, directory_name):
    """
    Search for an image file in a given directory and its subdirectories.

    :param file_name: Name of the image file to search for
    :param directory_name: Directory to search in
    :return: Full path of the found image file
    """
    files_found = []
    for path, subdirs, files in os.walk(directory_name):
        for name in files:
            if file_name == name:
                file_path = os.path.join(path, name)
                files_found.append(file_path)

    if files_found:
        print(files_found[0])
        return files_found[0]
    else:
        raise FileNotFoundError(f"Image file '{file_name}' not found in directory '{directory_name}'.")

def apply_cartoon_style_1(image):
    """
    Apply a cartoon-like effect to the image using edge detection and smoothing.

    :param image: PIL Image object
    :return: Processed PIL Image object with cartoon style 1
    """
    edges = image.filter(ImageFilter.FIND_EDGES)
    smooth_image = image.filter(ImageFilter.SMOOTH_MORE)
    cartoon_image = ImageOps.posterize(smooth_image, 4)
    return Image.blend(cartoon_image, edges, 0.3)

def apply_cartoon_style_2(image):
    """
    Apply a different cartoon-like effect to the image using edge enhancement and posterization.

    :param image: PIL Image object
    :return: Processed PIL Image object with cartoon style 2
    """
    edges = image.filter(ImageFilter.EDGE_ENHANCE)
    smooth_image = image.filter(ImageFilter.SMOOTH)
    cartoon_image = ImageOps.posterize(smooth_image, 6)
    return Image.blend(cartoon_image, edges, 0.5)

# Get user input for image file name and directory
image_name = input("Please enter the name of the image file that you want to process:    ")
image_directory = input("Please enter the directory that may contain the image:    ")

# Find the image file
image_path = Path(find_the_image(image_name, image_directory))
new_working_directory = image_path.parent
os.chdir(new_working_directory)  # Change working directory to the image's parent directory

# Load the image using Pillow
color_image = Image.open(image_path)

# Prompt user to select a cartoon style
cartoon_style_selection = input("This script currently has 2 styles. Please type 1 or 2.   ")

# Apply the selected cartoon style
if cartoon_style_selection == "1":
    cartoon_image_style_1 = apply_cartoon_style_1(color_image)
    cartoon_image_style_1.show()
elif cartoon_style_selection == "2":
    cartoon_image_style_2 = apply_cartoon_style_2(color_image)
    cartoon_image_style_2.show()
else:
    print("Invalid style selection.")
