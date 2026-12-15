"""
07 Buttons
==========
GUI idea : Button(command=method) calls the method with NO arguments.
           Other clickable widgets:
             Checkbutton - on/off, linked to a BooleanVar
             Radiobutton - pick one of many, linked to a shared IntVar/StringVar
           state="disabled" / "normal" turns a button off and on.
OOP idea : PegButton is a SUBCLASS of tk.Button. Each peg object keeps its
           own state (self.index) and has its own behaviour (cycle, reset).
           The app only talks to pegs through their methods: ENCAPSULATION.
           The colour images are a CLASS attribute, shared by all pegs,
           while index is an INSTANCE attribute, one per peg.

Run: python3 07_buttons.py
"""
import tkinter as tk

COLOURS = ["red", "orange", "yellow", "green", "blue", "purple"]


class PegButton(tk.Button):
    """A button that cycles through the Mastermind colours when clicked.

    macOS ignores bg= on Buttons, so each colour is shown as a small
    solid-colour IMAGE instead (see 10_images.py). That works everywhere.
    """
    EMPTY = "#9e9e9e"
    _swatches = {}                   # CLASS attribute: shared by every peg

    @classmethod
    def swatch(cls, colour):
        """Return a 36x36 image filled with colour (made once, then reused)."""
        if colour not in cls._swatches:
            img = tk.PhotoImage(width=36, height=36)
            img.put(colour, to=(0, 0, 36, 36))
            cls._swatches[colour] = img
        return cls._swatches[colour]

    def __init__(self, parent, on_change=None):
        super().__init__(parent, image=self.swatch(self.EMPTY), command=self.cycle)
        self.index = None            # None = no colour chosen yet
        self.on_change = on_change   # optional callback to tell the app

    def cycle(self):
        self.index = 0 if self.index is None else (self.index + 1) % len(COLOURS)
        self.show()
        if self.on_change:
            self.on_change()

    def reset(self):
        self.index = None
        self.show()

    def show(self):
        colour = self.EMPTY if self.index is None else COLOURS[self.index]
        self.config(image=self.swatch(colour))

    @property
    def colour(self):
        return None if self.index is None else COLOURS[self.index]


class ButtonDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("07 Buttons")

        # --- a row of PegButton objects --------------------------------
        tk.Label(self, text="Click the pegs to choose colours").pack(pady=(10, 0))
        row = tk.Frame(self)
        row.pack(pady=5)
        self.pegs = [PegButton(row, on_change=self.update_check_button)
                     for _ in range(4)]
        for i, peg in enumerate(self.pegs):
            peg.grid(row=0, column=i, padx=3)

        # --- normal buttons, one starts disabled -----------------------
        controls = tk.Frame(self)
        controls.pack(pady=5)
        self.check_btn = tk.Button(controls, text="Check guess",
                                   state="disabled", command=self.check)
        self.check_btn.pack(side="left", padx=3)
        tk.Button(controls, text="Clear", command=self.clear).pack(side="left", padx=3)

        # --- Checkbutton: an on/off setting ----------------------------
        self.allow_duplicates = tk.BooleanVar(value=True)
        tk.Checkbutton(self, text="Allow duplicate colours",
                       variable=self.allow_duplicates).pack(anchor="w", padx=10)

        # --- Radiobuttons: choose ONE option ---------------------------
        self.difficulty = tk.StringVar(value="Medium")
        box = tk.LabelFrame(self, text="Difficulty", padx=5, pady=5)
        box.pack(fill="x", padx=10, pady=5)
        for level in ("Easy", "Medium", "Hard"):
            tk.Radiobutton(box, text=level, value=level,
                           variable=self.difficulty).pack(side="left")

        self.output = tk.Label(self, text="", fg="blue", wraplength=300)
        self.output.pack(pady=(0, 10))

    def update_check_button(self):
        """Only allow checking once every peg has a colour."""
        ready = all(peg.colour for peg in self.pegs)
        self.check_btn.config(state="normal" if ready else "disabled")

    def check(self):
        guess = [peg.colour for peg in self.pegs]
        dupes = len(set(guess)) < len(guess)
        if dupes and not self.allow_duplicates.get():
            self.output.config(text="Duplicates are switched off!", fg="red")
            return
        self.output.config(fg="blue", text=f"Guess: {guess}\n"
                           f"Difficulty: {self.difficulty.get()}")

    def clear(self):
        for peg in self.pegs:
            peg.reset()
        self.update_check_button()
        self.output.config(text="")


if __name__ == "__main__":
    ButtonDemo().mainloop()
