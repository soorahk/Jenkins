from tkinter import *
from tkinter import messagebox, simpledialog
import sqlite3
import sys

# Ensure that the script receives the master password argument
if len(sys.argv) != 2:
    print("Usage: python script.py <master_password>")
    sys.exit(1)

# Store Master password
MASTER_PASSWORD = sys.argv[1]


def connect_to_database():
    """Establish a connection to the SQLite database."""
    try:
        connection = sqlite3.connect('password_manager.db')
        return connection
    except sqlite3.Error as e:
        print(f"Error: {e}")
        return None


def create_table(connection):
    """Create the passwords table if it doesn't exist."""
    try:
        cursor = connection.cursor()
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS passwords (
                website TEXT, 
                username TEXT, 
                password TEXT
            )"""
        )
        connection.commit()
    except sqlite3.Error as e:
        print(f"Error: {e}")


def add_password_to_db(connection):
    """Add a new password entry to the database."""
    if website_entry.get() and username_entry.get() and password_entry.get():
        try:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO passwords (website, username, password) VALUES (?, ?, ?)",
                (website_entry.get(), username_entry.get(), password_entry.get())
            )
            connection.commit()
            messagebox.showinfo("Success", "Password added to database!")
            clear_entries()
        except sqlite3.Error as e:
            print(f"Error: {e}")
            messagebox.showerror("Database Error", "Failed to add password.")
    else:
        messagebox.showwarning("Input Error", "Please fill all fields!")


def clear_entries():
    """Clear all entry fields."""
    website_entry.delete(0, END)
    username_entry.delete(0, END)
    password_entry.delete(0, END)


def display_records():
    """Display all password records from the database."""
    entered_password = simpledialog.askstring("Authentication", "Enter Master Password")
    if entered_password == MASTER_PASSWORD:
        query_button.config(text="Hide Records", command=hide_records)
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT rowid, website, username, password FROM passwords")
            records = cursor.fetchall()

            display_text = 'ID'.ljust(10) + 'Website'.ljust(40) + 'Username'.ljust(50) + 'Password'.ljust(60) + '\n'
            for record in records:
                display_text += f"{str(record[0]).ljust(10)}{str(record[1]).ljust(40)}{str(record[2]).ljust(50)}{str(record[3]).ljust(60)}\n"

            records_label.config(text=display_text)
        except sqlite3.Error as e:
            print(f"Error: {e}")
            messagebox.showerror("Database Error", "Failed to retrieve records.")
    else:
        messagebox.showerror("Authentication Failed", "Incorrect Master Password")


def hide_records():
    """Hide the displayed password records."""
    records_label.config(text="")
    query_button.config(text="Show Records", command=display_records)


def setup_gui():
    """Set up the graphical user interface."""
    global website_entry, username_entry, password_entry, query_button, records_label

    root = Tk()
    root.title("Password Manager")
    root.geometry("600x400")

    # Frame for entry fields and buttons
    frame = Frame(root, bg="#774A9F", bd=5)
    frame.place(relx=0.5, rely=0.4, relwidth=0.98, relheight=0.5, anchor="n")

    # Entry fields
    website_entry = Entry(root, width=30)
    website_entry.grid(row=1, column=1, padx=20, pady=5)
    username_entry = Entry(root, width=30)
    username_entry.grid(row=2, column=1, padx=20, pady=5)
    password_entry = Entry(root, width=30, show='*')
    password_entry.grid(row=3, column=1, padx=20, pady=5)

    # Labels for entry fields
    Label(root, text="Website:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
    Label(root, text="Username:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
    Label(root, text="Password:").grid(row=3, column=0, padx=10, pady=5, sticky="e")

    # Buttons
    Button(root, text="Add Password", command=lambda: add_password_to_db(connection)).grid(row=5, column=1, pady=5,
                                                                                           padx=15, ipadx=35)
    query_button = Button(root, text="Show Records", command=display_records)
    query_button.grid(row=6, column=1, pady=5, padx=5, ipadx=35)

    # Label for displaying records
    records_label = Label(frame, anchor="nw", justify="left", bg="#FFFFFF", padx=5, pady=5)
    records_label.place(relwidth=1, relheight=1)

    root.mainloop()


if __name__ == "__main__":
    connection = connect_to_database()
    if connection:
        create_table(connection)
        setup_gui()
    else:
        print("Failed to connect to the database.")
