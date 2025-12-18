from tkinter import Label, Tk
import time

# Create the main application window
main_window = Tk()
main_window.title("Digital Clock")
main_window.geometry("420x150")
main_window.resizable(1, 1)

# Define font and color settings
font_style = ("Boulder", 68, 'bold')
bg_color = "#f2e750"
fg_color = "#363529"
border_thickness = 25

# Create the label widget to display the time
clock_label = Label(main_window, font=font_style, bg=bg_color, fg=fg_color, bd=border_thickness)
clock_label.grid(row=0, column=1)

def update_clock():
    current_time = time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    clock_label.after(200, update_clock)

# Start the clock update function
update_clock()

# Run the Tkinter event loop
main_window.mainloop()
