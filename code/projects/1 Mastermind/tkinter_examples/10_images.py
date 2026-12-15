"""
10 Images
=========
GUI idea : tk.PhotoImage shows PNG/GIF images on Labels, Buttons and
           Canvases. Load one with PhotoImage(file="peg.png"). Here we DRAW
           the images pixel by pixel instead, so the example needs no files.
             img.put(colour, to=(x1, y1, x2, y2))  - colour a rectangle
             img.zoom(n) / img.subsample(n)       - scale up / down
             img.write("peg.png", format="png")   - save to disk
           GOTCHA: keep a reference to every image (e.g. in self.images).
           If Python garbage-collects it, the picture goes blank.
OOP idea : PegImages is a FACTORY: you ask it for a colour and it returns
           an image, making it the first time and CACHING it after that.

Run: python3 10_images.py
"""
import tkinter as tk

COLOURS = {"red": "#e53935", "orange": "#fb8c00", "yellow": "#fdd835",
           "green": "#43a047", "blue": "#1e88e5", "purple": "#8e24aa"}


class PegImages:
    """Makes round peg images in any colour, and remembers them."""

    def __init__(self, size=32):
        self.size = size
        self._cache = {}                     # colour -> PhotoImage

    def get(self, colour):
        if colour not in self._cache:
            self._cache[colour] = self._draw_peg(colour)
        return self._cache[colour]

    def _draw_peg(self, colour):
        s = self.size
        img = tk.PhotoImage(width=s, height=s)   # starts transparent
        r = s / 2 - 1
        cx = cy = s / 2
        for y in range(s):
            for x in range(s):
                inside = (x - cx + 0.5) ** 2 + (y - cy + 0.5) ** 2 <= r * r
                if not inside:
                    continue                         # leave transparent
                # a little white "shine" near the top-left
                shine = (x - cx * 0.7) ** 2 + (y - cy * 0.7) ** 2 < (r / 3) ** 2
                img.put("#ffffff" if shine else colour, to=(x, y, x + 1, y + 1))
        return img


class ImageDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("10 Images")
        self.pegs = PegImages(size=32)

        tk.Label(self, text="Peg images drawn in code (no files needed)").pack(pady=5)

        # 1) Images on Labels
        row = tk.Frame(self)
        row.pack()
        for name, hex_code in COLOURS.items():
            tk.Label(row, image=self.pegs.get(hex_code)).pack(side="left", padx=2)

        # 2) Image + text on a Button (compound says where the image goes)
        self.chosen = tk.Label(self, text="Click a button")
        btns = tk.Frame(self)
        btns.pack(pady=10)
        for name, hex_code in COLOURS.items():
            tk.Button(btns, text=name, image=self.pegs.get(hex_code),
                      compound="top",
                      command=lambda n=name: self.chosen.config(text=f"You chose {n}")
                      ).pack(side="left", padx=2)
        self.chosen.pack()

        # 3) zoom and subsample make NEW images: store them on self!
        big = self.pegs.get(COLOURS["blue"])
        self.big = big.zoom(3)          # 96 x 96
        self.small = big.subsample(2)   # 16 x 16
        sizes = tk.Frame(self)
        sizes.pack(pady=10)
        for img, label in ((self.small, "subsample(2)"), (big, "original"),
                           (self.big, "zoom(3)")):
            tk.Label(sizes, image=img, text=label, compound="bottom").pack(
                side="left", padx=10)

        # 4) Images on a Canvas
        canvas = tk.Canvas(self, width=300, height=60, bg="#8d6e63")
        canvas.pack(pady=(0, 10))
        for i, hex_code in enumerate(COLOURS.values()):
            canvas.create_image(30 + i * 48, 30, image=self.pegs.get(hex_code))

        tk.Button(self, text="Save red peg as red_peg.png",
                  command=self.save).pack(pady=(0, 10))

    def save(self):
        self.pegs.get(COLOURS["red"]).write("red_peg.png", format="png")
        self.chosen.config(text="Saved red_peg.png in the current folder")


if __name__ == "__main__":
    ImageDemo().mainloop()
