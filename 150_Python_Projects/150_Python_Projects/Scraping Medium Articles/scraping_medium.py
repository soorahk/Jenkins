import os
import sys
import requests
import re
from bs4 import BeautifulSoup

# Set the working directory to the directory of the current script
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def fetch_html():
    """Fetches the HTML content of the specified Medium article URL."""
    global article_url
    article_url = input('Enter the URL of a Medium article: ')
    if not re.match(r'https?://medium.com/', article_url):
        print('Please enter a valid Medium article URL.')
        sys.exit(1)
    response = requests.get(article_url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')
    return soup

def clean_text(text):
    """Cleans HTML tags and replaces some tags with specific strings."""
    replacements = {"<br>": "\n", "<br/>": "\n", "<li>": "\n"}
    replacements = {re.escape(k): v for k, v in replacements.items()}
    pattern = re.compile("|".join(replacements.keys()))
    text = pattern.sub(lambda m: replacements[re.escape(m.group(0))], text)
    text = re.sub(r'<.*?>', '', text)
    return text

def extract_text(soup):
    """Extracts and compiles text content from the HTML."""
    compiled_text = f'URL: {article_url}\n\n'
    title_section = soup.head.title.text.split('|')
    global article_title
    article_title = title_section[0].strip()
    compiled_text += f'Title: {article_title.upper()}\n{title_section[1].strip()}'

    headers = soup.find_all('h1')
    index = 1

    try:
        compiled_text += '\n\nINTRODUCTION\n'
        for element in list(headers[index].previous_siblings)[::-1]:
            compiled_text += f'\n{clean_text(str(element))}'
    except IndexError:
        pass

    compiled_text += f'\n\n{headers[index].text.upper()}'
    for element in headers[index].next_siblings:
        if element.name == 'h1':
            index += 1
            compiled_text += f'\n\n{headers[index].text.upper()}'
            continue
        compiled_text += f'\n{clean_text(str(element))}'
    return compiled_text

def save_text_file(text_content):
    """Saves the compiled text content to a file in the current directory."""
    if not os.path.exists('./scraped_articles'):
        os.mkdir('./scraped_articles')
    filename = f'./scraped_articles/{article_title.replace(" ", "_")}.txt'
    with open(filename, 'w', encoding='utf-8') as file:
        file.write(text_content)
    print(f'File saved as {filename}')

# Main driver code
if __name__ == '__main__':
    html_content = fetch_html()
    text_content = extract_text(html_content)
    save_text_file(text_content)
