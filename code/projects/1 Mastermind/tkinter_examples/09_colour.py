"""
09 Colour
=========
GUI idea : colours can be NAMES ("red", "steel blue") or HEX "#RRGGBB",
           where each pair is 00-FF (0-255) of red, green, blue.
             bg / fg                 - background / foreground (text)
             activebackground        - button colour while pressed
             highlightbackground     - border colour (also works on macOS)
           colorchooser.askcolor() opens the system colour picker.
           winfo_rgb() converts any colour to (r, g, b) numbers.
OOP idea : a Palette class owns the colour scheme. Widgets ask the palette
           for colours, so changing the theme means changing ONE object.

Run: python3 09_colour.py
"""
import tkinter as tk
from tkinter import colorchooser


class Palette:
    """Holds the six peg colours and the board theme."""
    THEMES = {
        "Classic": {"board": "#8d6e63", "hole": "#5d4037", "text": "white"},
        "Night":   {"board": "#263238", "hole": "#37474f", "text": "#b0bec5"},
        "Light":   {"board": "#eceff1", "hole": "#cfd8dc", "text": "black"},
    }

    def __init__(self):
        self.pegs = ["#e53935", "#fb8c00", "#fdd835", "#43a047", "#1e88e5", "#8e24aa"]
        self.theme_name = "Classic"

    @property
    def theme(self):
        return self.THEMES[self.theme_name]

    @staticmethod
    def to_hex(r, g, b):
        return f"#{r:02x}{g:02x}{b:02x}"

    def lighter(self, colour, widget, amount=0.4):
        """Mix a colour with white. winfo_rgb gives 0-65535 per channel."""
        r, g, b = (v // 257 for v in widget.winfo_rgb(colour))
        mix = lambda v: int(v + (255 - v) * amount)
        return self.to_hex(mix(r), mix(g), mix(b))


class ColourDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("09 Colour")
        self.palette = Palette()

        # Theme picker
        top = tk.Frame(self)
        top.pack(pady=5)
        tk.Label(top, text="Theme:").pack(side="left")
        self.theme_var = tk.StringVar(value=self.palette.theme_name)
        tk.OptionMenu(top, self.theme_var, *Palette.THEMES,
                      command=self.change_theme).pack(side="left")

        # The board: a row of swatches, each showing its hex code
        self.board = tk.Frame(self, padx=10, pady=10)
        self.board.pack(padx=10, pady=5)
        self.swatches = []
        for i in range(6):
            sw = tk.Label(self.board, width=8, height=3, relief="ridge", bd=3)
            sw.grid(row=0, column=i, padx=4)
            sw.bind("<Button-1>", lambda e, n=i: self.pick_colour(n))
            code = tk.Label(self.board, font=("Courier", 10))
            code.grid(row=1, column=i)
            self.swatches.append((sw, code))

        tk.Label(self, text="Click a swatch to change it with the colour picker.\n"
                            "Hover to see a lighter tint.").pack(pady=(0, 10))
        self.redraw()

    def redraw(self):
        theme = self.palette.theme
        self.board.config(bg=theme["board"])
        for i, (sw, code) in enumerate(self.swatches):
            colour = self.palette.pegs[i]
            sw.config(bg=colour)
            code.config(text=colour, bg=theme["board"], fg=theme["text"])
            # hover effect: lighter while the mouse is over the swatch
            sw.bind("<Enter>", lambda e, w=sw, c=colour:
                    w.config(bg=self.palette.lighter(c, w)))
            sw.bind("<Leave>", lambda e, w=sw, c=colour: w.config(bg=c))

    def change_theme(self, name):
        self.palette.theme_name = name
        self.redraw()

    def pick_colour(self, n):
        rgb, hex_code = colorchooser.askcolor(
            initialcolor=self.palette.pegs[n], title=f"Peg colour {n + 1}")
        if hex_code:                    # None if the user cancelled
            self.palette.pegs[n] = hex_code
            self.redraw()


if __name__ == "__main__":
    ColourDemo().mainloop()
