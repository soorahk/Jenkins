from PIL import Image, ImageFilter, ImageOps
import numpy as np
import os
from datetime import datetime
import tkinter as tk
from tkinter import filedialog


# Function to capture an image from the webcam using Tkinter dialog
def capture_image_from_webcam():
    # Open file dialog to choose a file (simulating webcam capture)
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])

    if file_path:
        # Simulate image capture (just copying the selected file to a new location)
        base_image = Image.open(file_path)
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        save_path = os.path.join('webcam', 'data', f'{timestamp}.png')
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        base_image.save(save_path)

        convert_to_sketch(save_path)


# Function to convert an image to a sketch
def convert_to_sketch(image_path):
    output_filename = input('Enter the filename for the output image (without extension): ')
    output_dir = os.path.join('.\\ImageToSketch\\sketches', output_filename)
    os.makedirs(output_dir, exist_ok=True)

    image = Image.open(image_path).convert('RGB')
    gray_image = ImageOps.grayscale(image)
    gray_image.save(os.path.join(output_dir, f'{output_filename}(gray).png'))

    inverted_image = ImageOps.invert(gray_image)
    inverted_image.save(os.path.join(output_dir, f'{output_filename}(inverted).png'))

    blurred_image = inverted_image.filter(ImageFilter.GaussianBlur(radius=10))
    blurred_image.save(os.path.join(output_dir, f'{output_filename}(blurred).png'))

    inverted_blurred_image = ImageOps.invert(blurred_image)

    # Create pencil sketch effect
    pencil_sketch = Image.blend(gray_image, inverted_blurred_image, alpha=0.5)
    pencil_sketch.save(os.path.join(output_dir, f'{output_filename}(final).png'))

    print(f'You can find the sketch here: {os.path.join(output_dir, f"{output_filename}(final).png")}')


# Main menu function
def main_menu():
    print('Enter the number according to your preference: ')
    print('1 - Capture image from webcam.')
    print('2 - Convert an existing image to a sketch.')
    print('3 - Exit')

    while True:
        choice = int(input('Enter your choice: '))
        if choice == 1:
            capture_image_from_webcam()
        elif choice == 2:
            image_path = input('Enter the path for the image to convert: ')
            convert_to_sketch(image_path)
        elif choice == 3:
            break
        else:
            print('Invalid choice. Please enter a valid number.')


if __name__ == '__main__':
    main_menu()
