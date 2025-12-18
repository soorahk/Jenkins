import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import ttk
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Initialize the Chrome WebDriver using ChromeDriverManager
driver_service = Service(ChromeDriverManager().install())

# Categories and their corresponding table IDs
stock_categories = {
    'Main Board Most Active Equities': 'mae_mainboard_tableC',
    'SME Most Active Equities': 'mae_sme_tableC',
    'ETFs Most Active Equities': 'mae_etf_tableC',
    'Price Spurts Most Active Equities': 'mae_pricespurts_tableC',
    'Volume Spurts Most Active Equities': 'mae_volumespurts_tableC'
}
top_20_categories = {
    'NIFTY 50 Top Gainers': 'topgainer-Table',
    'NIFTY 50 Top Losers': 'toplosers-Table'
}

# Generate the URL based on the user's selection
def create_url():
    selected_category = category_combobox.get()
    if selected_category in stock_categories:
        page = 'most-active-equities'
    else:
        page = 'top-gainers-loosers'
    return f'https://www.nseindia.com/market-data/{page}'

# Function to scrape stock data
def fetch_stock_data():
    url = create_url()
    driver = webdriver.Chrome(service=driver_service)
    driver.get(url)
    time.sleep(5)  # Wait for the page to load
    page_content = driver.page_source
    soup = BeautifulSoup(page_content, 'html.parser')
    selected_category = category_combobox.get()

    if selected_category in stock_categories:
        table_id = stock_categories[selected_category]
    else:
        table_id = top_20_categories[selected_category]

    stock_table = soup.find("table", {"id": table_id})
    rows = stock_table.findChildren('tr')

    stock_info = []
    for row in rows:
        cells = row.findChildren(['th', 'td'])
        row_data = [cell.text.strip() for cell in cells]
        stock_info.append(row_data)

    formatted_data = format_stock_info(stock_info)

    # Display the formatted stock data in the text widget
    stock_text_widget.config(state=tk.NORMAL)
    stock_text_widget.delete(1.0, "end")
    stock_text_widget.insert(1.0, formatted_data)
    stock_text_widget.config(state=tk.DISABLED)
    driver.quit()

# Format the scraped stock information
def format_stock_info(stock_info):
    formatted_output = ""
    for stock in stock_info:
        formatted_row = "".join(f"{cell:<20}" for cell in stock[:20])
        formatted_output += formatted_row + "\n"
    return formatted_output

# Initialize the Tkinter window
app_window = tk.Tk()
app_window.title('NSE Stock Data Viewer')
app_window.geometry('1200x700')
app_window.configure(bg='white')

# Set up the styles for the widgets
style = ttk.Style()
style.configure('TButton', font=('Helvetica', 14))
style.configure('TFrame', background='white')

# Create the title label
ttk.Label(app_window, text="NSE Stock Market Data Viewer",
          background='white', foreground="SpringGreen2",
          font=("Helvetica", 24, 'bold')).pack(pady=20)

# Create a frame to hold the combobox and button
input_frame = ttk.Frame(app_window, style='TFrame')
input_frame.pack(pady=10)

# Create the label for the category selection
ttk.Label(input_frame, text="Select a Market Data Category:",
          background='white', font=("Helvetica", 14)).grid(column=0, row=0, padx=10)

# Create the combobox for category selection
category_combobox = ttk.Combobox(input_frame, width=50, state='readonly', font="Helvetica 12")
category_combobox['values'] = list(stock_categories.keys()) + list(top_20_categories.keys())
category_combobox.grid(column=1, row=0, padx=10)
category_combobox.current(0)

# Create the button to fetch the stock data
fetch_button = ttk.Button(input_frame, text="Fetch Stock Data", style='TButton', command=fetch_stock_data)
fetch_button.grid(column=2, row=0, padx=10)

# Create a frame to contain the text widget
text_frame = ttk.Frame(app_window, style='TFrame')
text_frame.pack(pady=20, fill=tk.BOTH, expand=True)

# Create a text widget to display the stock data
stock_text_widget = tk.Text(text_frame, height=25, width=150, bg="alice blue", font=("Helvetica", 12))
stock_text_widget.pack(fill=tk.BOTH, expand=True)

# Start the Tkinter main loop
app_window.mainloop()
