from bs4 import BeautifulSoup
import requests


def fetch_random_wikipedia_article():
    """Fetches a random Wikipedia article and saves it to a text file."""
    url = "https://en.wikipedia.org/wiki/Special:Random"

    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching the article: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    try:
        with open("random_wiki.txt", "w", encoding='utf-8') as file:
            # Extract and write the article's heading
            heading = soup.find("h1").text
            file.write(heading + "\n")

            # Extract and write the paragraphs
            paragraphs = soup.select("p")
            for paragraph in paragraphs:
                file.write(paragraph.get_text() + "\n")

        print("File saved as random_wiki.txt")

    except IOError as e:
        print(f"Error writing to file: {e}")


if __name__ == "__main__":
    fetch_random_wikipedia_article()
