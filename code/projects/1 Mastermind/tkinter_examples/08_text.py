"""
08 Text
=======
GUI idea : three widgets show or take text.
             Label - display only (one or more lines)
             Entry - ONE line of input; read it with .get()
             Text  - MANY lines; read with .get("1.0", "end") and write with
                     .insert("end", ...). "1.0" means line 1, character 0.
           A StringVar links a variable to a widget: change the variable and
           the label updates itself. Fonts are (family, size, style) tuples.
           Text widgets can use TAGS to style parts of the text.
OOP idea : validation lives in its own method (parse_guess) that returns a
           result or raises an error. The GUI method just reports it.

Run: python3 08_text.py
Type a guess such as  R G B Y  and press Enter.
"""
import tkinter as tk

LETTERS = {"R": "red", "O": "orange", "Y": "yellow",
           "G": "green", "B": "blue", "P": "purple"}


class TextDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("08 Text")

        # Label with a big font
        tk.Label(self, text="Type-a-guess Mastermind",
                 font=("Courier", 18, "bold")).pack(pady=(10, 0))
        tk.Label(self, text="Letters: " + "  ".join(LETTERS),
                 font=("Helvetica", 11, "italic")).pack()

        # StringVar: the label shows whatever the variable holds
        self.status = tk.StringVar(value="Enter 4 letters, e.g. R G B Y")
        tk.Label(self, textvariable=self.status, fg="blue").pack(pady=5)

        # Entry: one line of input
        self.entry = tk.Entry(self, font=("Courier", 16), width=12, justify="center")
        self.entry.pack()
        self.entry.bind("<Return>", self.submit)
        self.entry.focus_set()

        # Text: a multi-line history, with coloured tags
        self.history = tk.Text(self, width=40, height=10, font=("Courier", 12))
        self.history.pack(padx=10, pady=10)
        for letter, colour in LETTERS.items():
            self.history.tag_config(letter, foreground=colour,
                                    font=("Courier", 12, "bold"))
        self.history.tag_config("error", foreground="grey",
                                font=("Courier", 12, "italic"))
        self.history.config(state="disabled")   # read-only for the user

        tk.Button(self, text="Save history to the console",
                  command=self.dump).pack(pady=(0, 10))

    # --- logic, kept apart from the GUI ---------------------------------
    @staticmethod
    def parse_guess(text):
        """Turn 'r g b y' or 'RGBY' into ['R','G','B','Y'], or raise ValueError."""
        letters = [ch for ch in text.upper() if not ch.isspace()]
        if len(letters) != 4:
            raise ValueError(f"need 4 letters, got {len(letters)}")
        bad = [ch for ch in letters if ch not in LETTERS]
        if bad:
            raise ValueError(f"unknown colour letter(s): {''.join(bad)}")
        return letters

    # --- GUI -------------------------------------------------------------
    def submit(self, event=None):
        text = self.entry.get()
        self.history.config(state="normal")         # unlock to write
        try:
            guess = self.parse_guess(text)
        except ValueError as err:
            self.status.set(f"Invalid: {err}")
            self.history.insert("end", f"{text!r}: {err}\n", "error")
        else:
            self.status.set("Guess recorded")
            for letter in guess:
                self.history.insert("end", letter + " ", letter)   # tagged
            self.history.insert("end", "\n")
            self.entry.delete(0, "end")              # clear the Entry
        self.history.config(state="disabled")
        self.history.see("end")                      # scroll to the bottom

    def dump(self):
        print(self.history.get("1.0", "end").rstrip())
        self.status.set("History printed in the terminal")


if __name__ == "__main__":
    TextDemo().mainloop()
