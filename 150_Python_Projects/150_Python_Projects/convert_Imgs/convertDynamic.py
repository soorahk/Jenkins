from PIL import Image
import sys
import os

try:
    image = None
    for directory_path, subdirs, file_names in os.walk("."):
        for file_name in file_names:
            if file_name.endswith('.jpg'):
                image = Image.open(file_name).convert("RGB")
                new_file_name = file_name.replace('jpg', 'png')
                image.save(new_file_name, "png")
            elif file_name.endswith('.png'):
                image = Image.open(file_name).convert("RGB")
                new_file_name = file_name.replace('png', 'jpg')
                image.save(new_file_name, "jpeg")
            else:
                print('No image to convert')
except IOError:
    print('Error processing files or directory!')
    sys.exit()
