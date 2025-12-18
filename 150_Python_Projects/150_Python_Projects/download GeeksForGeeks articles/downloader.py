import requests
from fpdf import FPDF
from bs4 import BeautifulSoup

# Article URL
URL = "https://www.geeksforgeeks.org/what-can-i-do-with-python/"


def fetch_article_content(url):
    # Send a GET request to fetch the article content
    response = requests.get(url)

    # Check if the request was successful
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')

        # Extract the title and article body
        title = soup.find('h1').get_text()
        paragraphs = soup.find_all('p')

        # Concatenate all paragraphs
        content = '\n'.join([p.get_text() for p in paragraphs])

        return title, content
    else:
        raise Exception("Failed to fetch the article. Please check the URL.")


def save_as_pdf(title, content, filename="article.pdf"):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    pdf.set_font("Arial", size=12)

    # Add the title
    pdf.set_font("Arial", style='B', size=16)
    pdf.multi_cell(0, 10, title)

    pdf.ln(10)

    # Add the article content
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, content)

    # Save the PDF file
    pdf.output(filename)


def download_article(url):
    try:
        title, content = fetch_article_content(url)
        save_as_pdf(title, content)
        print("Your article has been successfully downloaded as a PDF.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    url = input("Provide article URL: ")
    try:
        download_article(url)
    except Exception as e:
        print(f"Error: {e}")
