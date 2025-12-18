#!/usr/bin/env python

from PyPDF2 import PdfMerger

# Function to merge PDFs by appending one after the other
def merge_by_appending():
    pdf_merger = PdfMerger()

    # Open the first PDF file in binary read mode and append it
    with open("samplepdf1.pdf", "rb") as pdf1:
        pdf_merger.append(pdf1)

    # Append the second PDF file by specifying its path
    pdf_merger.append("samplepdf2.pdf")

    # Write the merged content to a new PDF file
    with open("merged_output_append.pdf", "wb") as merged_pdf:
        pdf_merger.write(merged_pdf)

# Function to merge PDFs by inserting one at a specific position
def merge_by_inserting():
    pdf_merger = PdfMerger()

    # Append the first PDF file
    pdf_merger.append("samplepdf1.pdf")

    # Insert the second PDF file at the beginning (position 0)
    pdf_merger.merge(0, "samplepdf2.pdf")

    # Write the merged content to a new PDF file
    with open("merged_output_insert.pdf", "wb") as merged_pdf:
        pdf_merger.write(merged_pdf)

if __name__ == "__main__":
    merge_by_appending()
    merge_by_inserting()
