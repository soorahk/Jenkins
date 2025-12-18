import requests
import os
from bs4 import BeautifulSoup, SoupStrainer

# Create the output directory if it doesn't exist
output_dir = os.path.join(os.getcwd(), 'HackerNews')
if not os.path.exists(output_dir):
    os.makedirs(output_dir)


def fetch_page(page_number, verbose=False):
    """
    Fetches a HackerNews page and saves the content to a text file.

    :param page_number: The page number to fetch (1-based index).
    :param verbose: Whether to print verbose output.
    """
    if page_number <= 0:
        raise ValueError('Page number must be greater than zero.')
    page_number = min(page_number, 20)

    if verbose:
        print(f'Fetching Page {page_number}...')

    try:
        response = requests.get(f'https://news.ycombinator.com/?p={page_number}')
        response.raise_for_status()

        # Use SoupStrainer to limit parsing to only the 'td' elements
        only_td = SoupStrainer('td')
        soup = BeautifulSoup(response.content, 'html.parser', parse_only=only_td)

        # Extract data
        titles = soup.find_all('td', class_='title')
        metrics = soup.find_all('td', class_='subtext')

        # Open file to write
        with open(os.path.join(output_dir, f'NewsPage{page_number}.txt'), 'w', encoding='utf-8') as file:
            file.write('-' * 80 + '\n')
            file.write(f'Page {page_number}\n')

            for title, metric in zip(titles, metrics):
                rank = title.find('span', class_='rank')
                article = title.find('a', class_='storylink')
                url = article['href'] if article and article['href'].startswith(
                    'https') else f'https://news.ycombinator.com/{article["href"]}' if article else 'No URL found'
                site = title.find('span', class_='sitestr')
                score = metric.find('span', class_='score')
                time = metric.find('span', class_='age')
                author = metric.find('a', class_='hnuser')

                file.write('\n' + '-' * 80 + '\n')
                file.write(
                    f'Article Number: {rank.text.replace(".", "") if rank else "Could not get article number"}\n')
                file.write(f'Article Title: {article.text if article else "Could not get article title"}\n')
                file.write(f'Source Website: {site.text if site else "https://news.ycombinator.com"}\n')
                file.write(f'Source URL: {url}\n')
                file.write(f'Article Author: {author.text if author else "Could not get article author"}\n')
                file.write(f'Article Score: {score.text if score else "Not Scored"}\n')
                file.write(f'Posted: {time.text if time else "Could not find when the article was posted"}\n')

    except requests.RequestException as e:
        print(f'Error fetching page {page_number}: {e}')


while True:
    try:
        num_pages = int(input('Enter the number of pages to fetch (max 20): '))
        verbose_mode = input('Want verbose output? (y/[n]): ').lower() == 'y'

        if num_pages > 20:
            print('A maximum of 20 pages can be fetched.')
        else:
            for page in range(1, num_pages + 1):
                fetch_page(page, verbose_mode)
            break

    except ValueError:
        print('Invalid input. Please enter a positive integer.')
