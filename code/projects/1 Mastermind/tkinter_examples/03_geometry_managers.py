"""
03 Geometry Managers
====================
GUI idea : a widget does not appear until a geometry manager places it.
             pack  - stacks widgets against a side (top, left...)
             grid  - rows and columns, like a spreadsheet
             place - exact x, y coordinates (or relative 0.0-1.0)
           RULE: never mix pack and grid in the SAME parent container.
           Here each manager gets its own Frame, so that rule is kept.
OOP idea : one method per layout keeps __init__ short and readable.

Run: python3 03_geometry_managers.py
"""
import tkinter as tk

COLOURS = ["red", "orange", "yellow", "green", "blue", "purple"]


class GeometryDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("03 Geometry Managers")

        # The three demo frames are themselves arranged with grid
        self.build_pack_demo().grid(row=0, column=0, padx=10, pady=10, sticky="n")
        self.build_grid_demo().grid(row=0, column=1, padx=10, pady=10, sticky="n")
        self.build_place_demo().grid(row=0, column=2, padx=10, pady=10, sticky="n")

    def build_pack_demo(self):
        frame = tk.LabelFrame(self, text="pack", padx=5, pady=5)
        tk.Label(frame, text="side='top'", bg="lightblue").pack(side="top", fill="x")
        tk.Label(frame, text="side='left'", bg="lightgreen").pack(side="left")
        tk.Label(frame, text="side='right'", bg="pink").pack(side="right")
        tk.Label(frame, text="expand + fill", bg="khaki").pack(
            side="bottom", expand=True, fill="both")
        return frame

    def build_grid_demo(self):
        frame = tk.LabelFrame(self, text="grid", padx=5, pady=5)
        # A Mastermind board is a grid: each row is a guess, each column a peg
        for row in range(4):
            tk.Label(frame, text=f"Guess {row + 1}").grid(row=row, column=0)
            for col in range(4):
                colour = COLOURS[(row + col) % len(COLOURS)]
                tk.Label(frame, bg=colour, width=3).grid(
                    row=row, column=col + 1, padx=2, pady=2)
        # columnspan makes one widget cover several columns
        tk.Button(frame, text="Check (columnspan=5)").grid(
            row=4, column=0, columnspan=5, sticky="ew", pady=(5, 0))
        return frame

    def build_place_demo(self):
        frame = tk.LabelFrame(self, text="place", width=180, height=150)
        frame.grid_propagate(False)   # keep the size we asked for
        frame.pack_propagate(False)
        tk.Label(frame, text="x=10, y=10", bg="lightblue").place(x=10, y=10)
        tk.Label(frame, text="relx=0.5, rely=0.5", bg="khaki").place(
            relx=0.5, rely=0.5, anchor="center")
        tk.Label(frame, text="bottom right", bg="pink").place(
            relx=1.0, rely=1.0, anchor="se", x=-5, y=-5)
        return frame


if __name__ == "__main__":
    GeometryDemo().mainloop()
