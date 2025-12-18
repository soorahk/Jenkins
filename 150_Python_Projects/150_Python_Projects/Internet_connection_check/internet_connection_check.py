import requests


def check_internet_connection():
    url_to_check = input("Enter the URL you want to check: ")
    print(f'Attempting to connect to {url_to_check} to determine internet connection status.')

    try:
        response = requests.get(url_to_check, timeout=10)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        print(f'Connection to {url_to_check} was successful.')
        return True
    except requests.RequestException:
        print(f'Failed to connect to {url_to_check}.')
        return False


# Run the function
print("Make sure Internet is connected")
check_internet_connection()
