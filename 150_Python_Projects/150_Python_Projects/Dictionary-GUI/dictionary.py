from tkinter import *
from tkinter import messagebox
from PyDictionary import PyDictionary

# Create the main application window
app = Tk()
app.title("Dictionary")
app.geometry("500x400")

# Initialize PyDictionary object
py_dict = PyDictionary()

def fetchMeaning():
    word_meaning = py_dict.meaning(word_entry.get())
    if word_meaning:
        if 'Noun' in word_meaning:
            meaning_text = word_meaning['Noun'][0]
        elif 'Verb' in word_meaning:
            meaning_text = word_meaning['Verb'][0]
        elif 'Adjective' in word_meaning:
            meaning_text = word_meaning['Adjective'][0]
        else:
            meaning_text = "Invalid word"
    else:
        messagebox.showinfo("Error", "Please enter a valid noun, pronoun, verb, or word.")
    # Display meaning in the label
    meaning_display.config(text=meaning_text)

# Header Label
header_label = Label(app, text="DICTIONARY", font=("Helvetica 35 bold"), foreground='Blue')
header_label.config(anchor=CENTER)
header_label.pack(pady=10)

# Frame for input box and search button
input_frame = Frame(app)
Label(input_frame, text="Enter Word", font=("Helvetica 15 bold")).pack(side=LEFT)
word_entry = Entry(input_frame, font=("Helvetica 15 bold"))
word_entry.pack(padx=10)
input_frame.pack()

search_button = Button(app, text="Search Word", font=("Helvetica 15 bold"), relief=RIDGE,
                       borderwidth=3, cursor="hand2", foreground='Green', command=fetchMeaning)
search_button.config(anchor=CENTER)
search_button.pack(pady=10)

# Frame to show meaning
meaning_frame = Frame(app)
Label(meaning_frame, text="Meaning: ", font=("Helvetica 15 bold")).pack(side=LEFT)
meaning_display = Label(meaning_frame, text="", font=("Helvetica 12"))
meaning_display.pack(pady=5)
meaning_frame.pack(pady=10)

# Start the Tkinter event loop
app.mainloop()
