import random
import tkinter as tk
from tkinter import messagebox

def start_game():
    global target_number, attempts
    target_number = random.randint(1, 9)
    attempts = 0
    guess_entry.delete(0, tk.END)
    feedback_label.config(text="Guess a number between 1 and 9")

def check_guess():
    global attempts
    try:
        user_guess = int(guess_entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")
        return

    attempts += 1

    if user_guess == target_number:
        feedback_label.config(
            text=f"Congratulations! You've guessed the number {target_number} in {attempts} attempts!"
        )
        messagebox.showinfo("Success", "You've guessed the correct number!")
        start_game()
    elif user_guess < target_number:
        feedback_label.config(text=f"Too low! Try guessing higher than {user_guess}.")
    else:
        feedback_label.config(text=f"Too high! Try guessing lower than {user_guess}.")

# Set up the main application window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x200")

# Instructions label
instruction_label = tk.Label(
    root, text="Welcome to the Number Guessing Game!", font=("Helvetica", 14)
)
instruction_label.pack(pady=10)

# Feedback label
feedback_label = tk.Label(root, text="", font=("Helvetica", 12))
feedback_label.pack(pady=5)

# Entry field for user's guess
guess_entry = tk.Entry(root, font=("Helvetica", 12))
guess_entry.pack(pady=10)

# Button to check the user's guess
guess_button = tk.Button(
    root, text="Check Guess", command=check_guess, font=("Helvetica", 12)
)
guess_button.pack(pady=5)

# Start the game initially
start_game()

# Run the main event loop
root.mainloop()
