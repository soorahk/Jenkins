import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import ttk, messagebox

# Dictionary containing category and corresponding URL slug
CATEGORY_SLUGS = {
    'Most Runs': 'most-runs',
    'Most Fours': 'most-fours',
    'Most Sixes': 'most-sixes',
    'Most Fifties': 'most-fifties',
    'Most Centuries': 'most-centuries',
    'Highest Scores': 'highest-scores',
    'Most Wickets': 'most-wickets',
    'Most Maidens': 'most-maidens',
    'Most Dot Balls': 'most-dot-balls',
    'Best Bowling Average': 'best-bowling-average',
    'Best Bowling Economy': 'best-bowling-economy',
    'Best Bowling Strike Rate': 'best-bowling-strike-rate'
}


def fetch_stats():
    """Fetch IPL stats based on user input and update the GUI."""
    category = category_combobox.get()
    year = year_combobox.get()
    slug = CATEGORY_SLUGS.get(category, 'most-runs')
    year_slug = 'all-time' if year == 'All time' else year

    url = f'https://www.iplt20.com/stats/{year_slug}/{slug}'

    try:
        response = requests.get(url)
        response.raise_for_status()
        print(f"Fetching data from URL: {url}")  # Debugging URL

        soup = BeautifulSoup(response.text, 'html.parser')

        # Print page content for debugging
        print(soup.prettify())

        # Check for a specific class or id if you know it, else use a general table selector
        table = soup.find('table', {'class': 'table'})
        if table is None:
            messagebox.showerror('Error', 'Table not found on the page.')
            return

        rows = table.find_all('tr')
        if not rows:
            messagebox.showerror('Error', 'No rows found in the table.')
            return

        stats = []
        for row in rows:
            cells = row.find_all(['th', 'td'])
            cell_values = [cell.get_text(strip=True) for cell in cells]
            if cell_values:
                stats.append(cell_values)

        if not stats:
            messagebox.showerror('Error', 'No data found in the table.')
            return

        display_stats(stats)

    except requests.RequestException as e:
        messagebox.showerror('Error', f'Failed to retrieve data: {e}')


def display_stats(stats):
    """Display the fetched stats in the Tkinter text widget."""
    stats_text = ''
    for row in stats:
        stats_text += ' | '.join(row) + '\n'

    text_box.config(state=tk.NORMAL)
    text_box.delete(1.0, tk.END)
    text_box.insert(tk.END, stats_text)
    text_box.config(state=tk.DISABLED)


# Create and configure the Tkinter window
window = tk.Tk()
window.title('IPL Statistics')
window.geometry('800x600')

# Title label
ttk.Label(window, text="IPL Statistics Viewer", font=("Helvetica", 20), background='blue', foreground='white').pack(
    pady=10)

# Category selection
ttk.Label(window, text="Select Category:", font=("Helvetica", 12)).pack(pady=5)
category_combobox = ttk.Combobox(window, values=list(CATEGORY_SLUGS.keys()), width=30, state='readonly')
category_combobox.set('Most Runs')
category_combobox.pack(pady=5)

# Year selection
ttk.Label(window, text="Select Year:", font=("Helvetica", 12)).pack(pady=5)
year_combobox = ttk.Combobox(window, values=[
    'All time', '2021', '2020', '2019', '2018', '2017', '2016', '2015',
    '2014', '2013', '2012', '2011', '2010', '2009', '2008'], width=30, state='readonly')
year_combobox.set('All time')
year_combobox.pack(pady=5)

# Search button
search_button = ttk.Button(window, text="Search", command=fetch_stats)
search_button.pack(pady=10)

# Text box for displaying stats
text_box = tk.Text(window, height=20, width=100, wrap=tk.WORD)
text_box.pack(pady=10)
text_box.config(state=tk.DISABLED)

# Run the Tkinter event loop
window.mainloop()
