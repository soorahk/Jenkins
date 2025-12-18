from tkinter import *
import calendar


def display_calendar():
    """Create a new window to display the calendar for the specified year."""
    year = int(year_input.get())

    # Create a new window
    calendar_window = Toplevel()
    calendar_window.title("Calendar for the Year")
    calendar_window.geometry("550x600")
    calendar_window.config(background="white")

    # Title label
    title_label = Label(calendar_window, text='CALENDAR', bg='dark grey', font=("times", 28, 'bold'))
    title_label.grid(row=1, column=1, pady=10)

    # Calendar data
    calendar_data = calendar.calendar(year)
    calendar_label = Label(calendar_window, text=calendar_data, font="consolas 10 bold", justify=LEFT)
    calendar_label.grid(row=2, column=1, padx=20)

    calendar_window.mainloop()


def main():
    """Create the main application window."""
    main_window = Tk()
    main_window.config(background="misty rose")
    main_window.title("Calendar Application")
    main_window.geometry("250x250")

    # Title label
    title_label = Label(main_window, text="CALENDAR", bg="lavender", font=("Helvetica", 28, 'bold', 'underline'))
    title_label.grid(row=1, column=1, pady=10)

    # Year input label
    year_label = Label(main_window, text="Enter Year", bg="peach puff", padx=10, pady=10)
    year_label.grid(row=3, column=1)

    # Year input field
    global year_input
    year_input = Entry(main_window)
    year_input.grid(row=4, column=1)

    # Show calendar button
    show_button = Button(main_window, text="Show Calendar", fg="Black", bg="lavender", command=display_calendar)
    show_button.grid(row=5, column=1, pady=10)

    # Close button
    close_button = Button(main_window, text="CLOSE", bg="peach puff", command=main_window.quit)
    close_button.grid(row=7, column=1, pady=10)

    main_window.mainloop()


if __name__ == "__main__":
    main()
