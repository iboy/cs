"""
05 Anchors
==========
GUI idea : anchors use compass points: n, ne, e, se, s, sw, w, nw, center.
             anchor=  (on a Label/Button) - where the TEXT sits inside it
             anchor=  (in pack/place)     - where the WIDGET sits in its space
             sticky=  (in grid)           - which cell edges the widget sticks
                                            to; "ew" or "nsew" stretch it
OOP idea : the grid of nine labels is built in a loop from a list, so
           there is no copy-and-paste. A small helper method handles the
           detail of making one demo label.

Run: python3 05_anchors.py
"""
import tkinter as tk

COMPASS = [["nw", "n", "ne"],
           ["w", "center", "e"],
           ["sw", "s", "se"]]


class AnchorDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("05 Anchors")

        # 1) anchor= on the widget: text position inside a big label
        tk.Label(self, text="1) Label(anchor=...) moves the text inside the label",
                 font=("Helvetica", 11, "bold")).pack(anchor="w", padx=10, pady=(10, 0))
        grid = tk.Frame(self)
        grid.pack(padx=10, pady=5)
        for r, row in enumerate(COMPASS):
            for c, point in enumerate(row):
                self.make_box(grid, point).grid(row=r, column=c, padx=2, pady=2)

        # 2) anchor= in pack: where a small widget sits in a wide space
        tk.Label(self, text="2) pack(anchor=...) moves the whole widget",
                 font=("Helvetica", 11, "bold")).pack(anchor="w", padx=10, pady=(10, 0))
        strip = tk.Frame(self, bg="#eeeeee")
        strip.pack(fill="x", padx=10, pady=5)
        for point in ("w", "center", "e"):
            tk.Label(strip, text=f"anchor='{point}'", bg="lightblue").pack(anchor=point)

        # 3) sticky= in grid: stretch or align inside a cell
        tk.Label(self, text="3) grid(sticky=...) aligns or stretches in a cell",
                 font=("Helvetica", 11, "bold")).pack(anchor="w", padx=10, pady=(10, 0))
        table = tk.Frame(self)
        table.pack(fill="x", padx=10, pady=(5, 10))
        table.columnconfigure(0, weight=1)
        for r, sticky in enumerate(["", "w", "e", "ew"]):
            tk.Label(table, text=f"sticky='{sticky}'", bg="khaki").grid(
                row=r, column=0, sticky=sticky, pady=1)

    def make_box(self, parent, point):
        """One fixed-size label whose text is anchored to a compass point."""
        return tk.Label(parent, text=point, anchor=point, width=12, height=3,
                        bg="lightgreen", relief="ridge")


if __name__ == "__main__":
    AnchorDemo().mainloop()
