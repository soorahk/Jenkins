from PIL import Image, ImageDraw
import numpy as np

path = input("Enter Path: ")

try:
    # Open the image using PIL
    img = Image.open(path)
    img.show()
except Exception as e:
    print("Path not found")
    exit()

# Convert the image to a NumPy array
array = np.array(img)
unique, counts = np.unique(array.reshape(-1, array.shape[-1]), axis=0, return_counts=True)

# Create a dictionary of unique colors and their occurrences
occurrence = {tuple(color): count for color, count in zip(unique, counts)}

# Sort the colors by occurrence in descending order
sorted_colors = sorted(occurrence, key=occurrence.get, reverse=True)
top_colors = sorted_colors[:3]

print(f"Top 3 colors: {top_colors}")

# Create a new image filled with the top 3 colors
image = Image.new("RGB", (300, 100))
draw = ImageDraw.Draw(image)

for i, color in enumerate(top_colors):
    draw.rectangle([i * 100, 0, (i + 1) * 100, 100], fill=color)

image.show()

# Create an image filled with the most frequent color
most_frequent_color = top_colors[0]
color_image = Image.new("RGB", (300, 300), most_frequent_color)

print(f"Most frequent color: {most_frequent_color}")
color_image.show()
