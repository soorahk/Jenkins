import re
import json
import requests
import datetime
from tqdm import tqdm
from bs4 import BeautifulSoup
from collections import defaultdict

# Initialize a defaultdict to store news data
news_data = defaultdict(list)

# Base URL for the source
base_url = 'https://www.moneycontrol.com/news/technical-call-221.html'

def fetch_page_links(url):
    """Fetch the page links from the main URL and scrape each page."""
    links_to_scrape = []
    response = requests.get(url).text
    soup = BeautifulSoup(response, 'lxml')

    # Extract links from pagination
    pagination = soup.find("div", attrs={"class": "pagenation"})
    if pagination:
        anchors = pagination.findAll('a', {'href': re.compile('^((?!void).)*$')})
        links_to_scrape = [anchor.attrs['href'] for anchor in anchors]

    for index, link in enumerate(tqdm(links_to_scrape, desc="Scraping pages")):
        full_url = 'https://www.moneycontrol.com' + link
        scrape_page(full_url, index)

def scrape_page(url, page_index):
    """Scrape the content from each page URL."""
    response = requests.get(url).text
    soup = BeautifulSoup(response, 'lxml')

    # Extract news information
    categories = soup.find("ul", {"id": "cagetory"})
    if categories:
        spans = categories.findAll('span')
        images = categories.findAll('img')

        image_sources = [image.attrs.get('src', '') for image in images]
        titles = [image.attrs.get('alt', '') for image in images]
        dates = [span.get_text() for span in spans]

        # Store the data in the defaultdict
        news_data[str(page_index)].append({
            'title': titles,
            'date': dates,
            'img_src': image_sources
        })

def save_to_json(data):
    """Save the data to a JSON file named with the current date."""
    today_date = datetime.date.today().strftime("%Y-%m-%d")
    filename = f'moneycontrol_{today_date}.json'
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

if __name__ == "__main__":
    fetch_page_links(base_url)
    save_to_json(news_data)
