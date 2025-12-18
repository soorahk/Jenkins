from urllib.request import urlopen
from urllib.error import URLError, HTTPError
import emoji

# Taking input URL from user
requestURL = input("Enter the URL to be invoked: ")

# Function to fetch the HTTP status code and corresponding message
def fetch_status_code(url):
    try:
        response = urlopen(url)
        # In case of success, prints success status code and thumbs_up emoji
        print('Status code :', response.status, emoji.emojize(':thumbs_up:'))
        print('Message : Request succeeded. Request returned message -', response.reason)
    except HTTPError as e:
        # In case of HTTP error, prints error status code and thumbs_down emoji
        print('Status code :', e.code, emoji.emojize(':thumbs_down:'))
        print('Message : Request failed. Request returned reason -', e.reason)
    except URLError as e:
        # In case of bad URL or connection failure, prints reason and thumbs_down emoji
        print('Error :', str(e.reason), emoji.emojize(':thumbs_down:'))
        print('Message : Failed to reach the server.')

# Call the function with the provided URL
fetch_status_code(requestURL)
