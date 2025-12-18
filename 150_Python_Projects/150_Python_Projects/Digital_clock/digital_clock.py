import tkinter as tk
from time import strftime


def apply_light_theme():
    # Clear existing theme frame
    for widget in main_window.winfo_children():
        widget.destroy()

    light_frame = tk.Frame(main_window, bg="white")
    light_frame.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.8)

    light_label = tk.Label(light_frame, font=('calibri', 40, 'bold'),
                           background='white', foreground='black')
    light_label.pack(anchor="s")

    def update_time():
        current_time = strftime('%I:%M:%S %p')
        light_label.config(text=current_time)
        light_label.after(1000, update_time)

    update_time()


def apply_dark_theme():
    # Clear existing theme frame
    for widget in main_window.winfo_children():
        widget.destroy()

    dark_frame = tk.Frame(main_window, bg="#22478a")
    dark_frame.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.8)

    dark_label = tk.Label(dark_frame, font=('calibri', 40, 'bold'),
                          background='#22478a', foreground='black')
    dark_label.pack(anchor="s")

    def update_time():
        current_time = strftime('%I:%M:%S %p')
        dark_label.config(text=current_time)
        dark_label.after(1000, update_time)

    update_time()


# Main window setup
main_window = tk.Tk()
main_window.title("Digital Clock")
main_window.geometry("420x150")

# Initial frame and label setup (default theme)
default_frame = tk.Frame(main_window, bg='#22478a')
default_frame.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.8)
default_label = tk.Label(default_frame, font=('calibri', 40, 'bold'),
                         background='#22478a', foreground='black')
default_label.pack(anchor="s")


def update_time():
    current_time = strftime('%I:%M:%S %p')
    default_label.config(text=current_time)
    default_label.after(1000, update_time)


update_time()

# Menu setup
menu_bar = tk.Menu(main_window)
theme_menu = tk.Menu(menu_bar, tearoff=0)
theme_menu.add_command(label="Light", command=apply_light_theme)
theme_menu.add_command(label="Dark", command=apply_dark_theme)
menu_bar.add_cascade(label="Theme", menu=theme_menu)
main_window.config(menu=menu_bar)

# Run the Tkinter event loop
main_window.mainloop()
