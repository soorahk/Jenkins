import tkinter as tk
from datetime import datetime

counter_value = 0
is_running = False


def update_timer(label):
    def tick():
        if is_running:
            global counter_value
            if counter_value == 0:
                display_text = 'Ready!'
            else:
                time_elapsed = datetime.utcfromtimestamp(counter_value)
                display_text = time_elapsed.strftime('%H:%M:%S')

            label['text'] = display_text

            label.after(1000, tick)
            counter_value += 1

    tick()


def start_timer(label):
    global is_running
    is_running = True
    update_timer(label)
    start_button['state'] = 'disabled'
    stop_button['state'] = 'normal'
    reset_button['state'] = 'normal'


def stop_timer():
    global is_running
    start_button['state'] = 'normal'
    stop_button['state'] = 'disabled'
    reset_button['state'] = 'normal'
    is_running = False


def reset_timer(label):
    global counter_value
    counter_value = 0
    if not is_running:
        reset_button['state'] = 'disabled'
        label['text'] = '00:00:00'
    else:
        label['text'] = '00:00:00'


root = tk.Tk()
root.title("Stopwatch")

root.minsize(width=250, height=70)
display_label = tk.Label(root, text='Ready!', fg='black', font='Verdana 30 bold')
display_label.pack()

button_frame = tk.Frame(root)
start_button = tk.Button(button_frame, text='Start', width=6, command=lambda: start_timer(display_label))
stop_button = tk.Button(button_frame, text='Stop', width=6, state='disabled', command=stop_timer)
reset_button = tk.Button(button_frame, text='Reset', width=6, state='disabled',
                         command=lambda: reset_timer(display_label))
button_frame.pack(anchor='center', pady=5)

start_button.pack(side='left')
stop_button.pack(side='left')
reset_button.pack(side='left')

root.mainloop()
