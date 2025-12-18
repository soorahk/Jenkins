import io
from PIL import Image
import pytesseract
from wand.image import Image as WandImage
import pyttsx3

# Initialize the text-to-speech engine
speech_engine = pyttsx3.init('sapi5')
voices = speech_engine.getProperty('voices')
speech_engine.setProperty('voice', voices[0].id)  # Set to the desired voice

def speak_text(text):
    """Convert text to speech."""
    speech_engine.say(text)
    speech_engine.runAndWait()

# Path to the Tesseract OCR executable
pytesseract.pytesseract.tesseract_cmd = r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"

def convert_pdf_to_images(pdf_file_path):
    """Convert each page of a PDF file to an image blob (JPEG)."""
    with WandImage(filename=pdf_file_path, resolution=300) as pdf_images:
        pdf_images = pdf_images.convert('jpeg')

        image_blobs = []

        # Convert each page of the PDF to a JPEG blob
        for page_image in pdf_images.sequence:
            with WandImage(image=page_image) as img:
                image_blobs.append(img.make_blob('jpeg'))

        return image_blobs

def extract_text_from_images(image_blobs):
    """Extract text from a list of image blobs using OCR."""
    extracted_text = []

    for blob in image_blobs:
        with Image.open(io.BytesIO(blob)) as img:
            text = pytesseract.image_to_string(img, lang='eng')
            extracted_text.append(text)

    return "\n".join(extracted_text)

def save_text_to_file(text, file_path):
    """Save the extracted text to a file."""
    with open(file_path, 'w') as file:
        file.write(text)

def main():
    pdf_file_path = "sample.pdf"  # Path to your PDF file
    output_text_file = "extracted_text.txt"  # Output file for extracted text

    # Convert PDF to images
    image_blobs = convert_pdf_to_images(pdf_file_path)

    # Extract text from the images
    extracted_text = extract_text_from_images(image_blobs)

    # Print and speak the extracted text
    print(extracted_text)
    speak_text(extracted_text)

    # Save the extracted text to a file
    save_text_to_file(extracted_text, output_text_file)

if __name__ == "__main__":
    main()
