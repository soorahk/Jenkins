from tkinter import *


def clear_inputs():
    name1_entry.delete(0, END)
    name2_entry.delete(0, END)
    result_entry.delete(0, END)
    # Set focus on the name1_entry box
    name1_entry.focus_set()


def calculate_status():
    name1 = name1_entry.get().strip()
    name2 = name2_entry.get().strip()
    name1_list = list(name1.replace(" ", ""))
    name2_list = list(name2.replace(" ", ""))

    result_entry.insert(10, flames_result(name1_list, name2_list))


def flames_result(name1_chars, name2_chars):
    # Remove common characters
    for char in name1_chars[:]:
        if char in name2_chars:
            name1_chars.remove(char)
            name2_chars.remove(char)

    total_count = len(name1_chars) + len(name2_chars)
    status = ["Friends", "Love", "Affection", "Marriage", "Enemy", "Siblings"]

    while len(status) > 1:
        index = (total_count % len(status) - 1)
        if index >= 0:
            status = status[index + 1:] + status[:index]
        else:
            status = status[:len(status) - 1]

    return status[0]


if __name__ == "__main__":
    # Create the main window
    root = Tk()
    root.configure(background='light pink')
    root.geometry("350x125")
    root.title("FLAMES Game")

    # Create labels
    label_name1 = Label(root, text="Name 1", fg='black', bg='light green')
    label_name2 = Label(root, text="Name 2", fg='black', bg='light blue')
    label_result = Label(root, text="Relationship Status", fg='black', bg='#FFE4C4')

    # Place labels on the grid
    label_name1.grid(row=1, column=0, sticky="E")
    label_name2.grid(row=2, column=0, sticky="E")
    label_result.grid(row=4, column=0, sticky="E")

    # Create entry fields
    name1_entry = Entry(root)
    name2_entry = Entry(root)
    result_entry = Entry(root)

    # Place entry fields on the grid
    name1_entry.grid(row=1, column=1, ipadx="50")
    name2_entry.grid(row=2, column=1, ipadx="50")
    result_entry.grid(row=4, column=1, ipadx="50")

    # Create buttons and attach functions
    calculate_button = Button(root, text="Flame", bg="#FF7F50", fg="black", command=calculate_status)
    clear_button = Button(root, text="Clear", bg="#CD5C5C", fg="black", command=clear_inputs)

    # Place buttons on the grid
    calculate_button.grid(row=3, column=1)
    clear_button.grid(row=5, column=1)

    # Run the GUI event loop
    root.mainloop()
