import os
import random
import pyperclip
from tkinter import *
from tkinter.ttk import *

class PasswordManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Manager")

        self.password_strength = IntVar()
        self.password_length = IntVar()

        # Create and arrange widgets
        self.setup_widgets()
        self.ensure_file_exists()

    def setup_widgets(self):
        # Length selection
        Label(self.root, text="Length:").grid(row=1, column=0, padx=10, pady=10)
        self.length_combo = Combobox(self.root, textvariable=self.password_length, values=[i for i in range(8, 33)])
        self.length_combo.set(12)
        self.length_combo.grid(row=1, column=1, padx=10, pady=10)

        # Password strength radio buttons
        Label(self.root, text="Strength:").grid(row=2, column=0, padx=10, pady=10)
        Radiobutton(self.root, text="Low", variable=self.password_strength, value=1).grid(row=2, column=1, padx=10, pady=10, sticky='W')
        Radiobutton(self.root, text="Medium", variable=self.password_strength, value=2).grid(row=2, column=1, padx=10, pady=10)
        Radiobutton(self.root, text="Strong", variable=self.password_strength, value=3).grid(row=2, column=1, padx=10, pady=10, sticky='E')

        # Buttons
        Button(self.root, text="Generate", command=self.generate_password).grid(row=3, column=0, padx=10, pady=10)
        Button(self.root, text="Copy", command=self.copy_password).grid(row=3, column=1, padx=10, pady=10)
        Button(self.root, text="Save", command=self.save_password).grid(row=3, column=2, padx=10, pady=10)
        Button(self.root, text="Show All Passwords", command=self.show_all_passwords).grid(row=3, column=3, padx=10, pady=10)

        # Labels and entries for user info
        Label(self.root, text="Username:").grid(row=4, column=0, padx=10, pady=10)
        self.username_entry = Entry(self.root)
        self.username_entry.grid(row=4, column=1, padx=10, pady=10)

        Label(self.root, text="Website:").grid(row=5, column=0, padx=10, pady=10)
        self.website_entry = Entry(self.root)
        self.website_entry.grid(row=5, column=1, padx=10, pady=10)

        Label(self.root, text="Generated Password:").grid(row=6, column=0, padx=10, pady=10)
        self.password_entry = Entry(self.root)
        self.password_entry.grid(row=6, column=1, padx=10, pady=10)

    def ensure_file_exists(self):
        if not os.path.exists("passwords.txt"):
            with open("passwords.txt", 'w') as file:
                pass

    def generate_password(self):
        length = self.password_length.get()
        strength = self.password_strength.get()
        password = self.create_password(length, strength)
        self.password_entry.delete(0, END)
        self.password_entry.insert(0, password)

    def create_password(self, length, strength):
        if strength == 1:
            characters = "abcdefghijklmnopqrstuvwxyz"
        elif strength == 2:
            characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
        elif strength == 3:
            characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()"
        else:
            return "Invalid strength"
        return ''.join(random.choice(characters) for _ in range(length))

    def copy_password(self):
        password = self.password_entry.get()
        pyperclip.copy(password)

    def save_password(self):
        username = self.username_entry.get()
        website = self.website_entry.get()
        password = self.password_entry.get()

        with open("passwords.txt", 'a') as file:
            file.write(f"---------------------------------\n")
            file.write(f"Username: {username}\n")
            file.write(f"Password: {password}\n")
            file.write(f"Website: {website}\n")
            file.write(f"---------------------------------\n\n")

    def show_all_passwords(self):
        with open("passwords.txt", 'r') as file:
            content = file.read()
        print(content)

if __name__ == "__main__":
    root = Tk()
    app = PasswordManager(root)
    root.mainloop()
