from bs4 import BeautifulSoup
import requests

def fetch_movie_details(movie_name):
    # Base URL of IMDb
    base_url = 'https://www.imdb.com'

    # Construct search URL
    search_url = f"{base_url}/find?q={'+'.join(movie_name.split())}&s=tt&ttype=ft&ref_=fn_ft"
    response = requests.get(search_url)
    soup = BeautifulSoup(response.text, 'html.parser')

    # Find the first result from the search page
    first_result = soup.find('td', class_='result_text')

    if not first_result:
        print("No movie with this name found!")
        return None

    # Get the link to the movie's main page
    movie_link = base_url + first_result.a['href']
    movie_name = first_result.a.text

    # Fetch movie details page
    response = requests.get(movie_link)
    soup = BeautifulSoup(response.text, 'html.parser')

    # Extract movie details
    movie_details = {
        'name': movie_name,
        'year': soup.find('span', id='titleYear').a.text if soup.find('span', id='titleYear') else 'Not available',
        'rating': soup.find('span', itemprop='ratingValue').text if soup.find('span', itemprop='ratingValue') else 'Not yet rated',
        'runtime': soup.find('time').text.strip() if soup.find('time') else 'Not available',
        'release_date': soup.find('a', title='See more release dates').text.strip() if soup.find('a', title='See more release dates') else 'Not available',
        'genres': [genre.text for genre in soup.findAll('span', class_='genre')],
        'directors': [a.text.strip() for a in soup.findAll('a', href=lambda href: href and 'tt_ov_dr' in href)],
        'writers': [a.text.strip() for a in soup.findAll('a', href=lambda href: href and 'tt_ov_wr' in href)],
        'cast': [a.text.strip() for a in soup.findAll('a', href=lambda href: href and 'tt_cl_t' in href)]
    }

    # Fetch the plot summary (if available)
    plot_summary_link = movie_link + 'plotsummary'
    response = requests.get(plot_summary_link)
    soup = BeautifulSoup(response.text, 'html.parser')

    plot_summary = soup.find('li', class_='ipl-zebra-list__item')
    movie_details['plot'] = plot_summary.p.text.strip() if plot_summary else 'Plot not available'

    return movie_details


if __name__ == "__main__":
    movie_name = input('Enter the movie name to fetch details: ')
    details = fetch_movie_details(movie_name)

    if details:
        print(f"\n{details['name']} ({details['year']})")
        print(f"Rating: {details['rating']}")
        print(f"Runtime: {details['runtime']}")
        print(f"Release Date: {details['release_date']}")
        print(f"Genres: {', '.join(details['genres'])}")
        print(f"Director: {', '.join(details['directors'])}")
        print(f"Writer: {details['writers']}")
        print(f"Cast: {', '.join(details['cast'])}")
        print(f"Plot Summary:\n{details['plot']}")
