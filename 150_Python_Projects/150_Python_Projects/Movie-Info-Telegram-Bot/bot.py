import logging
import requests
import re
from bs4 import BeautifulSoup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
import decouple

# Enable logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    level=logging.INFO)
logger = logging.getLogger(__name__)

# Telegram Bot Token
BOT_TOKEN = decouple.config("API_KEY")


def start_command(update, context):
    """Send a message when the command /start is issued."""
    update.message.reply_text(
        'Welcome! This bot provides movie information from IMDb.\n\n'
        'Use /movie movie_name to get the genre and rating of a movie.\n'
        'Use /category genre_name to get a list of movies in that genre.'
    )


def help_command(update, context):
    """Send a message when the command /help is issued."""
    update.message.reply_text('Help: Use /movie movie_name or /category genre_name')


def category_command(update, context):
    """Send a list of movies in the specified genre when the command /category is issued."""
    genre = update.message.text[10:].strip()
    imdb_url = 'https://www.imdb.com/search/title/'
    response = requests.get(imdb_url, params={'genres': genre})
    soup = BeautifulSoup(response.text, "html.parser")

    # Check if the genre is valid
    title = soup.find('title')
    if title and 'IMDb: Advanced Title Search' in title.string:
        update.message.reply_text("Sorry, no movies found for this genre. Try another genre.")
        return

    movies = []
    for a_tag in soup.find_all('a', href=True):
        match = re.search('/title/tt\d+/', a_tag['href'])
        if match:
            movie_title = a_tag.get_text()
            movies.append(movie_title)

    if movies:
        update.message.reply_text('\n'.join(movies))
    else:
        update.message.reply_text("No movies found for this genre.")


def movie_command(update, context):
    """Send the first 3 search results for the specified movie name."""
    movie_name = update.message.text[7:].strip()
    movie_details = fetch_movie_details(movie_name)

    if not movie_details:
        update.message.reply_text('No movie found with this name.')
        return

    response_text = '\n'.join([
        f"Title: {details['title']}\nGenre: {details['genre']}\nRating: {details['rating']}\nDetails: {details['url']}"
        for details in movie_details
    ])

    update.message.reply_text(response_text)


def fetch_movie_details(movie_name):
    """Fetch genre and rating information for the given movie name from IMDb."""
    imdb_search_url = 'https://www.imdb.com/find'
    response = requests.get(imdb_search_url, params={'q': movie_name, 'ref_': 'nv_sr_sm'})
    soup = BeautifulSoup(response.text, "html.parser")

    movie_results = []
    for a_tag in soup.find_all('a', href=True):
        match = re.search('/title/tt\d+/', a_tag['href'])
        if match:
            movie_url = 'https://www.imdb.com' + a_tag['href']
            movie_details = scrape_movie_page(movie_url)
            if movie_details:
                movie_results.append(movie_details)

        if len(movie_results) >= 3:
            break

    return movie_results


def scrape_movie_page(url):
    """Scrape the movie page for genre and rating."""
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find('title').get_text(strip=True).replace(' - IMDb', '')
    genre_elements = soup.find_all('a', href=True, title=True)
    genres = [a.get_text(strip=True) for a in genre_elements if '/search/title?genres=' in a['href']]
    genre_string = ', '.join(genres)

    rating_element = soup.find('span', itemprop='ratingValue')
    rating = rating_element.get_text(strip=True) if rating_element else 'Not Rated'

    movie_details = {
        'title': title,
        'genre': genre_string,
        'rating': rating,
        'url': url
    }

    return movie_details


def handle_error(update, context):
    """Log errors caused by updates."""
    logger.warning('Update "%s" caused error "%s"', update, context.error)


def main():
    """Start the bot."""
    updater = Updater(BOT_TOKEN, use_context=True)
    dispatcher = updater.dispatcher

    # Register command handlers
    dispatcher.add_handler(CommandHandler("start", start_command))
    dispatcher.add_handler(CommandHandler("help", help_command))
    dispatcher.add_handler(CommandHandler("category", category_command))
    dispatcher.add_handler(CommandHandler("movie", movie_command))

    # Register error handler
    dispatcher.add_error_handler(handle_error)

    # Start the bot
    updater.start_polling()
    updater.idle()


if __name__ == '__main__':
    main()
