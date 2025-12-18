import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image

# Initialize the Tkinter window
window = tk.Tk()
window.title('Image Converter')

# Create a canvas for layout
canvas = tk.Canvas(window, width=300, height=250, bg='orange', relief='raised')
canvas.pack()

# Create and configure a label
title_label = tk.Label(window, text='File Converter', bg='lightsteelblue2')
title_label.config(font=('helvetica', 20))
canvas.create_window(150, 60, window=title_label)

# Variable to store the image object
image = None

def load_image():
    '''Function to open an image file using a file dialog and store it'''
    global image
    file_path = filedialog.askopenfilename()
    if file_path:
        image = Image.open(file_path)
    else:
        messagebox.showerror("Error", "No file selected")

# Button to import JPEG files
button_import = tk.Button(text="Import JPEG File", command=load_image, bg='royalblue', fg='white', font=('helvetica', 12, 'bold'))
canvas.create_window(150, 130, window=button_import)

def convert_image_to_png():
    '''Function to save the loaded image as PNG to a user-specified location'''
    global image
    if image is None:
        messagebox.showerror("Error", "No image loaded")
    else:
        save_path = filedialog.asksaveasfilename(defaultextension='.png')
        if save_path:
            image.save(save_path)
        else:
            messagebox.showerror("Error", "No save location specified")

# Button to convert JPEG to PNG
button_convert = tk.Button(text='Convert JPEG to PNG', command=convert_image_to_png, bg='royalblue', fg='white', font=('helvetica', 12, 'bold'))
canvas.create_window(150, 180, window=button_convert)

# Start the Tkinter event loop
window.mainloop()
