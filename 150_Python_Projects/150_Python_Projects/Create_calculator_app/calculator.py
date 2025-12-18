# -*- coding: utf-8 -*-
from tkinter import Tk, END, Entry, N, E, S, W, Button
from tkinter import font
from tkinter import Label
from functools import partial


def append_to_entry(entry, char):
    entry.insert(END, char)


def remove_last_char(entry):
    current_text = entry.get()
    entry.delete(len(current_text) - 1)


def clear_entry(entry):
    entry.delete(0, END)


def evaluate_expression(entry):
    expression = entry.get()
    try:
        result = str(eval(expression.strip()))
    except ZeroDivisionError:
        show_error_popup()
        result = ""
    clear_entry(entry)
    entry.insert(END, result)


def show_error_popup():
    error_popup = Tk()
    error_popup.resizable(0, 0)
    error_popup.geometry("120x100")
    error_popup.title("Alert")
    error_message = Label(error_popup, text="Cannot divide by 0! \n Enter valid values")
    error_message.pack(side="top", fill="x", pady=10)
    ok_button = Button(error_popup, text="Okay", bg="#DDDDDD", command=error_popup.destroy)
    ok_button.pack()


def create_calculator():
    main_window = Tk()
    main_window.title("Calculator")
    main_window.resizable(0, 0)

    entry_font = font.Font(size=15)
    display_entry = Entry(main_window, justify="right", font=entry_font)
    display_entry.grid(row=0, column=0, columnspan=4, sticky=N + W + S + E, padx=5, pady=5)

    cal_button_bg = '#FF6600'
    num_button_bg = '#4B4B4B'
    other_button_bg = '#DDDDDD'
    text_fg = '#FFFFFF'
    button_active_bg = '#C0C0C0'

    num_button = partial(Button, main_window, fg=text_fg, bg=num_button_bg, padx=10, pady=3, activebackground=button_active_bg)
    cal_button = partial(Button, main_window, fg=text_fg, bg=cal_button_bg, padx=10, pady=3, activebackground=button_active_bg)

    button7 = num_button(text='7', command=lambda: append_to_entry(display_entry, '7'))
    button7.grid(row=2, column=0, pady=5)

    button8 = num_button(text='8', command=lambda: append_to_entry(display_entry, '8'))
    button8.grid(row=2, column=1, pady=5)

    button9 = num_button(text='9', command=lambda: append_to_entry(display_entry, '9'))
    button9.grid(row=2, column=2, pady=5)

    button_plus = cal_button(text='+', command=lambda: append_to_entry(display_entry, '+'))
    button_plus.grid(row=4, column=3, pady=5)

    button4 = num_button(text='4', command=lambda: append_to_entry(display_entry, '4'))
    button4.grid(row=3, column=0, pady=5)

    button5 = num_button(text='5', command=lambda: append_to_entry(display_entry, '5'))
    button5.grid(row=3, column=1, pady=5)

    button6 = num_button(text='6', command=lambda: append_to_entry(display_entry, '6'))
    button6.grid(row=3, column=2, pady=5)

    button_minus = cal_button(text='-', command=lambda: append_to_entry(display_entry, '-'))
    button_minus.grid(row=3, column=3, pady=5)

    button1 = num_button(text='1', command=lambda: append_to_entry(display_entry, '1'))
    button1.grid(row=4, column=0, pady=5)

    button2 = num_button(text='2', command=lambda: append_to_entry(display_entry, '2'))
    button2.grid(row=4, column=1, pady=5)

    button3 = num_button(text='3', command=lambda: append_to_entry(display_entry, '3'))
    button3.grid(row=4, column=2, pady=5)

    button_multiply = cal_button(text='*', command=lambda: append_to_entry(display_entry, '*'))
    button_multiply.grid(row=2, column=3, pady=5)

    button0 = num_button(text='0', command=lambda: append_to_entry(display_entry, '0'))
    button0.grid(row=5, column=0, pady=5)

    button_dot = num_button(text='.', command=lambda: append_to_entry(display_entry, '.'))
    button_dot.grid(row=5, column=1, pady=5)

    button_divide = Button(main_window, text='/', fg=text_fg, bg=cal_button_bg, padx=10, pady=3, command=lambda: append_to_entry(display_entry, '/'))
    button_divide.grid(row=1, column=3, pady=5)

    button_backspace = Button(main_window, text='<-', bg=other_button_bg, padx=10, pady=3, command=lambda: remove_last_char(display_entry), activebackground=button_active_bg)
    button_backspace.grid(row=1, column=0, columnspan=2, padx=3, pady=5, sticky=N + S + E + W)

    button_clear = Button(main_window, text='C', bg=other_button_bg, padx=10, pady=3, command=lambda: clear_entry(display_entry), activebackground=button_active_bg)
    button_clear.grid(row=1, column=2, pady=5)

    button_equals = Button(main_window, text='=', fg=text_fg, bg=cal_button_bg, padx=10, pady=3, command=lambda: evaluate_expression(display_entry), activebackground=button_active_bg)
    button_equals.grid(row=5, column=3, pady=5)

    button_power = Button(main_window, text='^', fg=text_fg, bg=cal_button_bg, padx=10, pady=3, command=lambda: append_to_entry(display_entry, '**'))
    button_power.grid(row=5, column=2, pady=5)

    main_window.mainloop()


if __name__ == '__main__':
    create_calculator()
