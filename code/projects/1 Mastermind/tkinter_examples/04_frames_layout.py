"""
04 Frames: Layout and Positioning
=================================
GUI idea : a Frame is an invisible container. Real layouts are frames
           inside frames: split the window into regions, then lay out
           each region on its own. Useful options:
             padx / pady    - space OUTSIDE a widget (in grid/pack)
             ipadx / ipady  - space INSIDE a widget
             sticky         - which edges a widget stretches to in its cell
             rowconfigure / columnconfigure(weight=1) - which rows/columns
                              grow when the window is resized
OOP idea : COMPOSITION. The window "has a" Header, "has a" Board and
           "has a" SidePanel. Each panel is its own class (a tk.Frame
           subclass) that knows how to build itself.

Run: python3 04_frames_layout.py   (try resizing the window)
"""
import tkinter as tk


class Header(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#263238")
        tk.Label(self, text="MASTERMIND", fg="white", bg="#263238",
                 font=("Helvetica", 18, "bold")).pack(pady=8)


class Board(tk.Frame):
    """The guess rows. Grows when the window grows."""
    ROWS, PEGS = 8, 4

    def __init__(self, parent):
        super().__init__(parent, bg="#8d6e63", padx=10, pady=10)
        for r in range(self.ROWS):
            self.rowconfigure(r, weight=1)          # rows share extra height
            tk.Label(self, text=str(r + 1), bg="#8d6e63", fg="white").grid(
                row=r, column=0, padx=(0, 8))
            for c in range(self.PEGS):
                self.columnconfigure(c + 1, weight=1)
                hole = tk.Label(self, bg="#5d4037", width=3, height=1)
                hole.grid(row=r, column=c + 1, padx=3, pady=3, sticky="nsew")


class SidePanel(tk.Frame):
    """Fixed-width panel of controls."""
    def __init__(self, parent):
        super().__init__(parent, bg="#eceff1", padx=10, pady=10)
        tk.Label(self, text="Guesses left: 8", bg="#eceff1").pack(anchor="w")
        tk.Label(self, text="Score: 0", bg="#eceff1").pack(anchor="w", pady=(0, 10))
        for text in ("Check guess", "Clear row", "New game"):
            tk.Button(self, text=text).pack(fill="x", pady=2, ipady=3)


class FramesApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("04 Frames")
        self.geometry("460x420")
        self.minsize(360, 320)

        # Composition: build the window from panel objects
        self.header = Header(self)
        self.board = Board(self)
        self.side = SidePanel(self)

        self.header.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.board.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        self.side.grid(row=1, column=1, sticky="ns", padx=(0, 10), pady=10)

        # Only row 1 / column 0 (the board) take extra space on resize
        self.rowconfigure(1, weight=1)
        self.columnconfigure(0, weight=1)


if __name__ == "__main__":
    FramesApp().mainloop()
