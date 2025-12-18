import os
import shutil

# Change to the Downloads directory
os.chdir(input("Enter the Directory which you want to sort:"))

# Dictionary of file extensions and their corresponding folder names
file_categories = {
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".tgz", ".rar", ".tar"],
    "Documents": [".pdf", ".docx", ".csv", ".xlsx", ".pptx", ".doc", ".ppt", ".xls"],
    "Installers": [".msi", ".exe"],
    "Scripts": [".py", ".c", ".cpp", ".php"],
    "Designs": [".xd", ".psd"],
    "Others": []  # Category for files that don't match any known extensions
}

# Function to determine the category of a file based on its extension
def determine_category(filename):
    for category, extensions in file_categories.items():
        for ext in extensions:
            if filename.lower().endswith(ext):
                return category
    return "Others"  # Default category for unknown extensions

# Create destination folders if they don't exist
for category in file_categories:
    os.makedirs(f"../download-sorting/{category}", exist_ok=True)

# Iterate through each file in the Downloads directory
for filename in os.listdir():
    if os.path.isfile(filename):  # Ensure that we're only sorting files
        category = determine_category(filename)
        destination = f"../download-sorting/{category}"
        try:
            shutil.move(filename, destination)
        except shutil.Error:
            print(f"{filename} already exists in {category} category.")

print("File sorting completed, and check for download-sorting folder in you directory ")
