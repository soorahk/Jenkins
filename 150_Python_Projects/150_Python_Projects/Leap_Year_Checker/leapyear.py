import tkinter as tk
from tkinter import messagebox

# Function to check if a year is a leap year
def is_leap_year(year):
    """
    Determine if a given year is a leap year.
    """
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# Function to handle button click
def check_leap_year():
    try:
        # Get user input from the entry widget
        year_input = int(year_entry.get())
        # Check if the input year is a leap year
        if is_leap_year(year_input):
            result_message = f"{year_input} is a leap year!"
        else:
            result_message = f"{year_input} is not a leap year."
        # Display result in a messagebox
        messagebox.showinfo("Result", result_message)
    except ValueError:
        # Handle invalid input
        messagebox.showerror("Invalid Input", "Please enter a valid year.")

# Create the main window
window = tk.Tk()
window.title("Leap Year Checker")
window.geometry("300x150")

# Create and place widgets
tk.Label(window, text="Enter a year:").pack(pady=10)

year_entry = tk.Entry(window)
year_entry.pack(pady=5)

check_button = tk.Button(window, text="Check Leap Year", command=check_leap_year)
check_button.pack(pady=20)

# Start the GUI event loop
window.mainloop()
