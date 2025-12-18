import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Standard Calculator")
root.resizable(0, 0)

# Create an entry field for displaying the input and output
display = tk.Entry(root,
                   width=35,
                   bg='#f0ffff',
                   fg='black',
                   borderwidth=5,
                   justify='right',
                   font='Calibri 15')
display.grid(row=0, column=0, columnspan=3, padx=12, pady=12)


def append_to_display(character):
    """Append a character to the entry field."""
    current_text = display.get()
    display.delete(0, tk.END)
    display.insert(0, current_text + character)


def clear_display():
    """Clear the entry field."""
    display.delete(0, tk.END)


def set_operation(operator):
    """Store the first operand and operator, and update the display."""
    global first_operand, current_operator
    first_operand = display.get()
    current_operator = operator
    display.insert(tk.END, operator)
    try:
        first_operand = float(first_operand)
    except ValueError:
        clear_display()


def calculate_result():
    """Compute the result based on the operator and operands."""
    try:
        expression = display.get()
        second_operand = float(expression.split(current_operator)[1])
        first_operand_value = float(first_operand)

        if current_operator == '+':
            result = first_operand_value + second_operand
        elif current_operator == '-':
            result = first_operand_value - second_operand
        elif current_operator == 'x':
            result = first_operand_value * second_operand
        elif current_operator == '/':
            result = first_operand_value / second_operand
    except ZeroDivisionError:
        result = 'Undefined'
    except ValueError:
        result = 'Error'

    display.delete(0, tk.END)
    display.insert(0, str(result))


# Define buttons
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('x', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('+', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('-', 4, 3),
    ('AC', 0, 3)
]

for (text, row, column) in buttons:
    if text == 'AC':
        button = tk.Button(root, text=text, padx=20, pady=10, command=clear_display, font='Calibri 12')
    elif text == '=':
        button = tk.Button(root, text=text, padx=39, pady=10, command=calculate_result, font='Calibri 12')
    else:
        button = tk.Button(root, text=text, padx=40, pady=10,
                           command=lambda t=text: append_to_display(t) if t not in '+-x/' else set_operation(t),
                           font='Calibri 12')

    button.grid(row=row, column=column)

# Start the Tkinter event loop
root.mainloop()
