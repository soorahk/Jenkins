import tkinter as tk
import random
import math

# Define character sets for password generation
ALPHA = "abcdefghijklmnopqrstuvwxyz"
NUMERIC = "0123456789"
SPECIAL = "@#$%&*"


def generate_password(length):
    # Calculate lengths for each character set
    alpha_len = length // 2
    num_len = math.ceil(length * 0.30)
    special_len = length - (alpha_len + num_len)

    password = []

    def add_characters(length, characters, is_alpha=False):
        for _ in range(length):
            char = random.choice(characters)
            if is_alpha and random.choice([True, False]):
                char = char.upper()
            password.append(char)

    # Generate different parts of the password
    add_characters(alpha_len, ALPHA, True)
    add_characters(num_len, NUMERIC)
    add_characters(special_len, SPECIAL)

    # Shuffle the password list to randomize the order
    random.shuffle(password)

    # Convert list to string
    return ''.join(password)


def on_generate_password():
    try:
        # Get password length from user input
        length = int(length_entry.get())
        if length < 1:
            raise ValueError
        # Generate password and update the result label
        password = generate_password(length)
        result_label.config(text=f"Generated Password: {password}")
    except ValueError:
        result_label.config(text="Please enter a valid number greater than 0.")


# Create the main window
root = tk.Tk()
root.title("Password Generator")

# Create and place widgets
tk.Label(root, text="Enter Password Length:").pack(pady=10)
length_entry = tk.Entry(root)
length_entry.pack(pady=5)
generate_button = tk.Button(root, text="Generate Password", command=on_generate_password)
generate_button.pack(pady=10)
result_label = tk.Label(root, text="")
result_label.pack(pady=10)

# Run the application
root.mainloop()
