import os
import zipfile
import sys
import argparse


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Extract files from a ZIP archive.")
    parser.add_argument("-f", "--file", required=True, help="Path to the ZIP file")
    return vars(parser.parse_args())


def validate_zip_file(file_path):
    """Check if the specified file exists and is a ZIP file."""
    if not os.path.exists(file_path):
        print("Error: The specified file does not exist.")
        sys.exit(1)

    if not file_path.lower().endswith(".zip"):
        print("Error: The specified file is not a ZIP archive.")
        sys.exit(1)


def extract_zip(file_path):
    """Extract the contents of the ZIP file to a directory."""
    base_name = os.path.splitext(os.path.basename(file_path))[0]
    target_directory = os.path.join(os.getcwd(), base_name)

    # Create the target directory if it doesn't exist
    if not os.path.exists(target_directory):
        os.makedirs(target_directory)

    try:
        with zipfile.ZipFile(file_path, 'r') as zip_ref:
            zip_ref.extractall(target_directory)
        print("Extraction completed successfully!")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    args = parse_arguments()
    zip_file_path = args['file']
    validate_zip_file(zip_file_path)
    extract_zip(zip_file_path)
