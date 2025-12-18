import tabula
import os


def convert_pdf_to_csv(pdf_filename="sample1"):
    """
    Converts a PDF file to a CSV file using Tabula.

    :param pdf_filename: The base name of the PDF file (without extension).
    :return: None
    """
    print("[INFO] Starting the PDF to CSV conversion...")

    # Set default filenames and paths
    pdf_file = f"{pdf_filename}.pdf"
    csv_file = f"{pdf_filename}.csv"
    current_dir = os.getcwd()
    pdf_path = os.path.join(current_dir, pdf_file)
    csv_path = os.path.join(current_dir, csv_file)

    print(f"[INFO] PDF file: {pdf_file}")
    print(f"[INFO] CSV file: {csv_file}")
    print(f"[INFO] Current Directory: {current_dir}\n")

    # Check if the PDF file exists
    if os.path.exists(pdf_path):
        print(f"[INFO] PDF found: {pdf_file}\n")
    else:
        print("[WARNING] Default PDF not found. Searching for another PDF in the directory...")
        pdf_files = [file for file in os.listdir(current_dir) if file.endswith(".pdf")]

        if len(pdf_files) == 1:
            pdf_path = os.path.join(current_dir, pdf_files[0])
            print(f"[INFO] PDF found: {pdf_files[0]}\n")
        elif len(pdf_files) > 1:
            print(
                "[ERROR] Multiple PDFs found. Please ensure only one PDF is in the directory or specify the correct file.")
            return
        else:
            print("[ERROR] No PDF files found. Exiting the script!")
            return

    # Check if the CSV file exists; if not, create it
    if os.path.exists(csv_path):
        print(f"[INFO] CSV file already exists: {csv_file}\n")
    else:
        print(f"[INFO] CSV file not found. Creating a new CSV file: {csv_file}\n")
        with open(csv_path, "w") as file:
            pass  # Create an empty CSV file

    # Convert PDF to CSV using Tabula
    try:
        print("[INFO] Converting PDF to CSV...")
        tabula.convert_into(pdf_path, csv_path, output_format="csv", pages="all")
        print(f"[SUCCESS] PDF successfully converted to CSV: {csv_path}\n")
    except Exception as e:
        print(f"[ERROR] Failed to convert PDF to CSV. Error: {e}")

    print("[INFO] PDF to CSV conversion completed!")


# Run the program
convert_pdf_to_csv()
