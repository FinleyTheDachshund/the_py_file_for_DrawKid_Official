import tkinter as tk
from tkinter import colorchooser, simpledialog

class DrawerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Drawer - Custom Drawing App")
        self.root.geometry("900x700")
        
        # Default settings
        self.brush_color = "#000000"
        self.brush_size = 5
        self.brush_type = "round" # options: round, square
        
        # 1. Build the Menu Bar
        self.create_menu()
        
        # 2. Build Tools / Controls Panel at the bottom
        self.create_tools_panel()
        
        # 3. Build the Drawing Canvas Area
        self.canvas_width = 750
        self.canvas_height = 500
        
        canvas_frame = tk.Frame(root, bg="#dddddd")
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        self.canvas = tk.Canvas(
            canvas_frame, 
            bg="white", 
            width=self.canvas_width, 
            height=self.canvas_height,
            cursor="pencil"
        )
        self.canvas.pack(anchor=tk.CENTER, expand=True)
        
        # Mouse tracking variables
        self.last_x = None
        self.last_y = None
        
        # Bind mouse actions for drawing
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<ButtonRelease-1>", self.stop_draw)

    def create_menu(self):
        menubar = tk.Menu(self.root)
        
        # File Menu
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New Canvas...", command=self.resize_canvas, accelerator="Ctrl+N")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)
        
        self.root.config(menu=menubar)
        
        # Keyboard shortcut for Ctrl+N
        self.root.bind("<Control-n>", lambda event: self.resize_canvas())
        self.root.bind("<Control-N>", lambda event: self.resize_canvas())

    def create_tools_panel(self):
        tools_frame = tk.Frame(self.root, bg="#333333", height=60)
        tools_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Color Picker Button
        color_btn = tk.Button(tools_frame, text="🎨 Color Wheel", command=self.choose_color, bg="#555555", fg="white", font=("Arial", 10, "bold"))
        color_btn.pack(side=tk.LEFT, padx=10, pady=10)
        
        # Brush Size Label & Buttons
        size_label = tk.Label(tools_frame, text="Size:", bg="#333333", fg="white")
        size_label.pack(side=tk.LEFT, padx=5)
        
        for s in [2, 5, 10, 20]:
            b = tk.Button(tools_frame, text=str(s), command=lambda sz=s: self.set_size(sz), width=2)
            b.pack(side=tk.LEFT, padx=2, pady=10)
            
        # Brush Shape Selector
        shape_label = tk.Label(tools_frame, text="Shape:", bg="#333333", fg="white")
        shape_label.pack(side=tk.LEFT, padx=10)
        
        round_btn = tk.Button(tools_frame, text="Round", command=lambda: self.set_shape("round"))
        round_btn.pack(side=tk.LEFT, padx=2, pady=10)
        
        square_btn = tk.Button(tools_frame, text="Square", command=lambda: self.set_shape("square"))
        square_btn.pack(side=tk.LEFT, padx=2, pady=10)
        
        # Clear Canvas Button
        clear_btn = tk.Button(tools_frame, text="🧹 Clear All", command=self.clear_canvas, bg="#d9534f", fg="white", font=("Arial", 10, "bold"))
        clear_btn.pack(side=tk.RIGHT, padx=10, pady=10)

    def resize_canvas(self):
        # Popup dialog to change width and height
        new_w = simpledialog.askinteger("New Canvas", "Enter Canvas Width (px):", initialvalue=self.canvas_width, minval=100, maxval=2000)
        new_h = simpledialog.askinteger("New Canvas", "Enter Canvas Height (px):", initialvalue=self.canvas_height, minval=100, maxval=2000)
        
        if new_w and new_h:
            self.canvas_width = new_w
            self.canvas_height = new_h
            self.canvas.config(width=new_w, height=new_h)
            self.clear_canvas()

    def choose_color(self):
        # Opens the system color wheel/picker window
        color_code = colorchooser.askcolor(title="Choose Brush Color", color=self.brush_color)
        if color_code[1]:
            self.brush_color = color_code[1]

    def set_size(self, size):
        self.brush_size = size

    def set_shape(self, shape):
        self.brush_type = shape

    def clear_canvas(self):
        self.canvas.delete("all")

    def start_draw(self, event):
        self.last_x = event.x
        self.last_y = event.y

    def draw(self, event):
        if self.last_x is not None and self.last_y is not None:
            x, y = event.x, event.y
            r = self.brush_size
            
            # Draw based on selected brush type
            if self.brush_type == "round":
                self.canvas.create_oval(x - r, y - r, x + r, y + r, fill=self.brush_color, outline=self.brush_color)
            else:
                self.canvas.create_rectangle(x - r, y - r, x + r, y + r, fill=self.brush_color, outline=self.brush_color)
                
        self.last_x = event.x
        self.last_y = event.y

    def stop_draw(self, event):
        self.last_x = None
        self.last_y = None

if __name__ == "__main__":
    root = tk.Tk()
    app = DrawerApp(root)
    root.mainloop()