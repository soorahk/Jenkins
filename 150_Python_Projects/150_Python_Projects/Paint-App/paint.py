import tkinter as tk
import tkinter.font as tkFont

class DrawingApp:

    tool = "pencil"
    mouse_button = "up"
    prev_x, prev_y = None, None
    start_x, start_y, end_x, end_y = None, None, None, None

    @staticmethod
    def exit_app(event=None):
        root.quit()

    def __init__(self, root):
        self.canvas = tk.Canvas(root, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.canvas.bind("<Motion>", self.mouse_movement)
        self.canvas.bind("<ButtonPress-1>", self.mouse_button_down)
        self.canvas.bind("<ButtonRelease-1>", self.mouse_button_up)

        menu_bar = tk.Menu(root)

        tool_menu = tk.Menu(menu_bar, tearoff=0)
        tool_menu.add_command(label="Line", command=self.select_line_tool)
        tool_menu.add_command(label="Pencil", command=self.select_pencil_tool)
        tool_menu.add_command(label="Arc", command=self.select_arc_tool)
        tool_menu.add_command(label="Rectangle", command=self.select_rectangle_tool)
        tool_menu.add_command(label="Oval", command=self.select_oval_tool)
        tool_menu.add_command(label="Text", command=self.select_text_tool)
        tool_menu.add_command(label="Eraser", command=self.select_eraser_tool)

        tool_menu.add_separator()
        tool_menu.add_command(label="Quit", command=self.exit_app)

        menu_bar.add_cascade(label="Tools", menu=tool_menu)
        root.config(menu=menu_bar)

    def select_line_tool(self):
        self.tool = "line"

    def select_pencil_tool(self):
        self.tool = "pencil"

    def select_arc_tool(self):
        self.tool = "arc"

    def select_rectangle_tool(self):
        self.tool = "rectangle"

    def select_oval_tool(self):
        self.tool = "oval"

    def select_text_tool(self):
        self.tool = "text"

    def select_eraser_tool(self):
        self.tool = "eraser"

    def mouse_button_down(self, event=None):
        self.mouse_button = "down"
        self.start_x = event.x
        self.start_y = event.y

    def mouse_button_up(self, event=None):
        self.mouse_button = "up"
        self.prev_x, self.prev_y = None, None

        self.end_x = event.x
        self.end_y = event.y

        if self.tool == "line":
            self.draw_line(event)
        elif self.tool == "pencil":
            self.draw_pencil(event)
        elif self.tool == "arc":
            self.draw_arc(event)
        elif self.tool == "oval":
            self.draw_oval(event)
        elif self.tool == "rectangle":
            self.draw_rectangle(event)
        elif self.tool == "text":
            self.draw_text(event)
        elif self.tool == "eraser":
            self.erase(event)

    def mouse_movement(self, event=None):
        if self.tool == "pencil":
            self.draw_pencil(event)
        elif self.tool == "eraser":
            self.erase(event)

        self.prev_x = event.x
        self.prev_y = event.y

    def draw_pencil(self, event=None):
        if self.mouse_button == "down":
            if self.prev_x is not None and self.prev_y is not None:
                self.canvas.create_line(self.prev_x, self.prev_y, event.x, event.y, smooth=True)

    def draw_line(self, event=None):
        if None not in (self.start_x, self.end_x, self.start_y, self.end_y):
            self.canvas.create_line(self.start_x, self.start_y, event.x, event.y, smooth=True, fill="green")

    def draw_arc(self, event=None):
        if None not in (self.start_x, self.end_x, self.start_y, self.end_y):
            coords = self.start_x, self.start_y, self.end_x, self.end_y
            self.canvas.create_arc(coords, start=0, extent=150, style=tk.ARC, fill="blue")

    def draw_oval(self, event=None):
        if None not in (self.start_x, self.end_x, self.start_y, self.end_y):
            self.canvas.create_oval(self.start_x, self.start_y, event.x, event.y, fill="midnight blue", outline="yellow", width=2)

    def draw_rectangle(self, event=None):
        if None not in (self.start_x, self.end_x, self.start_y, self.end_y):
            self.canvas.create_rectangle(self.start_x, self.start_y, event.x, event.y, fill="red", outline="pink", width=2)

    def draw_text(self, event=None):
        if None not in (self.start_x, self.start_y):
            text_font = tkFont.Font(family="Helvetica", size=20, weight="bold", slant="italic")
            self.canvas.create_text(self.start_x, self.start_y, fill="lightblue", font=text_font, text="Hello!")

    def erase(self, event=None):
        if self.mouse_button == "down":
            self.canvas.create_rectangle(event.x-10, event.y-10, event.x+10, event.y+10, fill="white", outline="white")


root = tk.Tk()
root.title("Drawing Application")
drawing_app = DrawingApp(root)
root.mainloop()
