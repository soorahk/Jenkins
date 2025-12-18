from bs4 import BeautifulSoup
import requests as req

# List to hold currency information
currency_list = []

# Fetch the main page
main_page = req.get('https://www.x-rates.com/').text

# Parse the page content
soup = BeautifulSoup(main_page, 'html.parser')

# Find all options in the dropdown, excluding the last 11
options = soup.find_all('option')[:-11]

# Extract and store currency information
for option in options:
    short_code = option.text[:option.text.find(" ")]
    full_name = option.text[option.text.find(" ") + 3:]
    currency_info = {'name': full_name, 'short': short_code}
    currency_list.append(currency_info)
    print(f'{len(currency_list)}. {currency_info["name"]} ({currency_info["short"]})')

# Get the user's currency choice
index = int(input('Enter your currency\'s position number: ')) - 1
selected_currency = currency_list[index]
amount = input(
    f'\033cEnter amount of {selected_currency["name"].lower()} (use a dot for decimals, not a comma): '
)

# Create URL for currency conversion table
conversion_url = f'https://www.x-rates.com/table/?from={selected_currency["short"]}&amount={amount}'

# Fetch the conversion table page
conversion_page = req.get(conversion_url).text

# Parse the conversion table page
soup = BeautifulSoup(conversion_page, 'html.parser')

# Find the table rows containing exchange rates
table_rows = soup.find('table', attrs={'class': 'tablesorter'}).find_all('tr')[1:]

# Display the conversion results
print(f'\033cFor {amount} {selected_currency["name"].lower()}s you\'ll get:')

for row in table_rows:
    columns = row.find_all('td')
    exchange_data = {
        'currency': columns[0].text,
        'rate': float(columns[1].text)
    }
    print(f'{exchange_data["rate"]:.3f} {exchange_data["currency"]}')
