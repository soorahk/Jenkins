import PyPDF2
import os

# Create the "temp" directory if it doesn't exist
if not os.path.isdir("temp"):
    os.mkdir("temp")

# Get input for the PDF file path and the output text file path
pdfpath = input("Enter the full path of your PDF file: ")  # Provide the full path to your PDF file
txtpath = input("Enter the full path of your output TXT file: ")  # Provide the full path for the output text file

# Define a base directory for temporary files
BASEDIR = os.path.realpath("temp")
print("Temporary directory:", BASEDIR)

# Use default txtpath if the user did not provide one
if not txtpath:
    txtpath = os.path.join(BASEDIR, os.path.basename(pdfpath).replace(".pdf", "") + ".txt")

# Open the PDF file
with open(pdfpath, 'rb') as pdfobj:
    pdfreader = PyPDF2.PdfReader(pdfobj)
    x = len(pdfreader.pages)

    # Extract text from each page and write to the txt file
    for i in range(x):
        page = pdfreader.pages[i]
        text = page.extract_text()
        with open(txtpath, 'a+', encoding='utf-8') as f:
            f.write(text)
        print(text)  # You can remove this line if you don't want to print the text
