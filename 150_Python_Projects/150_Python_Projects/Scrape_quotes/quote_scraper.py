import requests
from bs4 import BeautifulSoup
import csv

# URL to the website
base_url = 'http://quotes.toscrape.com'


def fetch_page(url):
    """Fetches HTML content from a URL and returns a BeautifulSoup object."""
    response = requests.get(url)
    response.raise_for_status()  # Raise HTTPError for bad responses
    return BeautifulSoup(response.text, 'html.parser')


def write_quotes_to_csv(filename, quotes):
    """Writes quotes data to a CSV file."""
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        fieldnames = ['quote', 'author', 'tags']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for quote in quotes:
            writer.writerow(quote)


def main():
    """Main function to scrape quotes and write them to CSV."""
    all_quotes = []
    url = base_url
    while True:
        try:
            soup = fetch_page(url)
            quotes = soup.find_all('div', class_='quote')

            for quote in quotes:
                text = quote.find('span', class_='text').text
                author = quote.find('small', class_='author').text
                tags = [tag.text for tag in quote.find_all('a', class_='tag')]
                all_quotes.append({'quote': text, 'author': author, 'tags': ', '.join(tags)})

            next_button = soup.find('li', class_='next')
            if not next_button:
                break

            next_url = base_url + next_button.a['href']
            url = next_url
        except Exception as e:
            print(f'An error occurred: {e}')
            break

    write_quotes_to_csv('quotes_list.csv', all_quotes)
    print('Quotes have been successfully written to quotes_list.csv')


if __name__ == '__main__':
    main()
