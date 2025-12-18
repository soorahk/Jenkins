import tkinter as tk
import random


class SudokuApp:
    # Canvas background color
    canvas_bg = "#fafafa"
    # Grid line colors
    line_normal = "#4f4f4f"
    line_thick = "#000000"
    # Cell highlight colors
    highlight_editable = "#15fa00"
    highlight_clue = "#d61111"

    def __init__(self, master):
        self.grid_cells = {}
        self.edit_entry = None
        self.canvas_width = 300
        self.canvas_height = 300
        self.cell_size = self.canvas_width / 9

        self.canvas = tk.Canvas(master, bg=self.canvas_bg, width=self.canvas_width, height=self.canvas_height)
        self.entry = tk.Entry(self.canvas)
        self.entry.bind("<KeyRelease>", self.on_key_release)
        self.canvas.grid(columnspan=3)
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        self.btn_solve = tk.Button(master, text='Solve', command=self.solve_wrapper, width=8)
        self.btn_solve.grid(row=1, padx=5, pady=5)
        self.btn_generate = tk.Button(master, text='Generate', command=self.generate_puzzle, width=8)
        self.btn_generate.grid(row=1, column=1, padx=5, pady=5, sticky=tk.E)

        self.difficulty_var = tk.IntVar(master, 1)
        self.difficulty_selector = tk.OptionMenu(master, self.difficulty_var, 1, 2, 3, 4, 5)
        self.difficulty_selector.grid(row=1, column=2, pady=5, sticky=tk.W)

        self.draw_grid()
        self.generate_puzzle()  # Populate the grid initially

    def draw_grid(self):
        for x in range(1, 9):
            width = 2 if x % 3 == 0 else 1
            color = self.line_thick if x % 3 == 0 else self.line_normal
            self.canvas.create_line(self.cell_size * x, 0, self.cell_size * x, self.canvas_height, width=width,
                                    fill=color)

        for y in range(1, 9):
            width = 2 if y % 3 == 0 else 1
            color = self.line_thick if y % 3 == 0 else self.line_normal
            self.canvas.create_line(0, self.cell_size * y, self.canvas_width, self.cell_size * y, width=width,
                                    fill=color)

    def on_canvas_click(self, event):
        x, y = event.x, event.y
        cell_x = int(x / self.cell_size)
        cell_y = int(y / self.cell_size)
        rect_x = cell_x * self.cell_size
        rect_y = cell_y * self.cell_size

        coords = [rect_x, rect_y, rect_x + self.cell_size, rect_y, rect_x + self.cell_size, rect_y + self.cell_size,
                  rect_x, rect_y + self.cell_size]
        cell_info = self.get_cell_info(cell_x, cell_y)

        if cell_info[1]:
            highlight = self.canvas.create_polygon(coords, outline=self.highlight_editable, fill='', width=3)
            self.open_edit_window(rect_x, rect_y)
        else:
            highlight = self.canvas.create_polygon(coords, outline=self.highlight_clue, fill='', width=3)

        self.canvas.after(200, lambda: self.canvas.delete(highlight))

    def open_edit_window(self, x, y):
        if self.edit_entry is not None:
            self.canvas.delete(self.edit_entry)

        self.edit_entry = self.canvas.create_window(x + 1, y + 1, window=self.entry, width=self.cell_size - 1,
                                                    height=self.cell_size - 2, anchor=tk.NW)
        self.entry.delete(0, tk.END)
        self.entry.focus_set()

    def on_key_release(self, event):
        value = self.entry.get().strip()
        try:
            value = int(value)
            if value < 1 or value > 9:
                raise ValueError
        except ValueError:
            print("Invalid input!")
            self.entry.delete(0, tk.END)
        else:
            x, y = self.entry.winfo_x() // self.cell_size, self.entry.winfo_y() // self.cell_size
            self.update_cell(value, x, y)
            self.canvas.delete(self.edit_entry)

    def update_cell(self, value, x, y, editable=True):
        cell_info = self.get_cell_info(x, y)
        cell_info[0] = value
        cell_info[1] = editable
        text = str(value) if value != 0 else ' '
        self.canvas.itemconfigure(cell_info[2], text=text)
        self.canvas.update()
        self.grid_cells[(x, y)] = cell_info

    def get_cell_info(self, x, y):
        x, y = int(x), int(y)
        return self.grid_cells.get((x, y), [0, True, None])

    def populate_grid(self, grid):
        for i in range(9):
            for j in range(9):
                cell_value = grid[i][j]
                text_x = j * self.cell_size + self.cell_size / 2
                text_y = i * self.cell_size + self.cell_size / 2
                if cell_value == 0:
                    text_id = self.canvas.create_text(text_x, text_y, text=' ', font=('Times', 14))
                    self.grid_cells[(j, i)] = [cell_value, True, text_id]
                else:
                    text_id = self.canvas.create_text(text_x, text_y, text=cell_value, font=('Times', 15, 'bold'))
                    self.grid_cells[(j, i)] = [cell_value, False, text_id]

    def clear_grid(self):
        for i in range(9):
            for j in range(9):
                self.update_cell(0, i, j)

    def solve_wrapper(self):
        global count
        count = 0
        self.canvas.delete(self.edit_entry)
        self.btn_generate.config(state='disabled')
        self.btn_solve.config(state='disabled')
        self.solve()
        self.btn_generate.config(state='normal')
        self.btn_solve.config(state='normal')

    def solve(self):
        global count
        x, y = self.find_empty_cell()
        if (x, y) == (None, None):
            print("Solved after", count, "recursive calls.")
            return True

        count += 1
        for num in range(1, 10):
            if self.is_subgrid_safe(num, x, y) and self.is_cell_safe(num, x, y):
                self.update_cell(num, x, y, False)
                if self.solve():
                    return True
                self.update_cell(0, x, y, True)

        return False

    def generate_puzzle(self):
        self.btn_solve.config(state='disabled')
        self.btn_generate.config(state='disabled')

        numbers = list(range(1, 10))
        rand_grid = [[0] * 9 for _ in range(9)]
        self.clear_grid()

        for i in range(9):
            if i % 3 == 0:
                random.shuffle(numbers)
            row = [0] * 9
            for j in range(3):
                pos = i // 3 * 3 + j
                row[pos] = numbers[i % 3 * 3 + j]
            rand_grid[i] = row

        self.populate_grid(rand_grid)

        difficulty = self.difficulty_var.get()
        cells_to_remove = difficulty * 15  # Increase number of cells to remove based on difficulty

        for _ in range(cells_to_remove):
            i, j = random.randint(0, 8), random.randint(0, 8)
            self.update_cell(0, i, j, True)

        for cell in self.grid_cells.values():
            if cell[1]:
                self.canvas.itemconfigure(cell[2], font=('Times', 14))
            else:
                self.canvas.itemconfigure(cell[2], font=('Times', 15, 'bold'))

        self.btn_generate.config(state='normal')
        self.btn_solve.config(state='normal')

    def find_empty_cell(self):
        for i in range(9):
            for j in range(9):
                if self.get_cell_info(j, i)[1]:
                    return j, i
        return None, None

    def is_subgrid_safe(self, value, x, y):
        subgrid_x = (x // 3) * 3
        subgrid_y = (y // 3) * 3
        for i in range(subgrid_x, subgrid_x + 3):
            for j in range(subgrid_y, subgrid_y + 3):
                if value == self.get_cell_info(i, j)[0] and not self.get_cell_info(i, j)[1]:
                    return False
        return True

    def is_cell_safe(self, value, x, y):
        for i in range(9):
            if value == self.get_cell_info(x, i)[0] and not self.get_cell_info(x, i)[1]:
                return False
            if value == self.get_cell_info(i, y)[0] and not self.get_cell_info(i, y)[1]:
                return False
        return True


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Sudoku Solver")
    app = SudokuApp(root)
    root.mainloop()
