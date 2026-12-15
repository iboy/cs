"""
02 Dialogues
============
GUI idea : dialogues are small pop-up windows. tkinter gives you ready-made
           ones (messagebox, simpledialog, filedialog). They are MODAL:
           the code waits on that line until the user answers.
           For anything custom, make a Toplevel (a second window).
OOP idea : RulesDialog INHERITS from tk.Toplevel, so a custom dialogue is
           just another class. Creating one is "RulesDialog(self)".

Run: python3 02_dialogues.py
"""
import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog


class RulesDialog(tk.Toplevel):
    """A custom modal dialogue that shows the rules of Mastermind."""

    RULES = ("The computer picks a secret code of 4 colours.\n\n"
             "After each guess you get feedback:\n"
             "  black peg = right colour, right place\n"
             "  white peg = right colour, wrong place\n\n"
             "Crack the code in 10 guesses or fewer!")

    def __init__(self, parent):
        super().__init__(parent)
        self.title("Rules")
        self.transient(parent)        # stay on top of the parent window
        tk.Label(self, text=self.RULES, justify="left",
                 padx=20, pady=20).pack()
        tk.Button(self, text="Got it", command=self.destroy).pack(pady=(0, 15))
        self.grab_set()               # make it modal: block the main window
        self.wait_window()            # pause here until it is closed


class DialogueDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("02 Dialogues")
        self.geometry("320x330")

        self.status = tk.Label(self, text="Click a button", fg="blue")
        self.status.pack(pady=10)

        # A list of (label, method) pairs lets a loop build the buttons
        for text, method in [("Info message", self.show_info),
                             ("Warning message", self.show_warning),
                             ("Yes / No question", self.ask_yes_no),
                             ("Ask for a name", self.ask_name),
                             ("Ask for a number", self.ask_number),
                             ("Choose a file", self.choose_file),
                             ("Custom: show rules", self.show_rules)]:
            tk.Button(self, text=text, width=22, command=method).pack(pady=2)

    def show_info(self):
        messagebox.showinfo("Well done", "You cracked the code!")
        self.status.config(text="Info closed")

    def show_warning(self):
        messagebox.showwarning("Careful", "Only 2 guesses left.")
        self.status.config(text="Warning closed")

    def ask_yes_no(self):
        answer = messagebox.askyesno("Play again?", "Start a new game?")
        self.status.config(text=f"askyesno returned {answer}")   # True/False

    def ask_name(self):
        name = simpledialog.askstring("Player", "Enter your name:", parent=self)
        self.status.config(text=f"askstring returned {name!r}")  # None if cancelled

    def ask_number(self):
        n = simpledialog.askinteger("Difficulty", "Code length (3-6):",
                                    minvalue=3, maxvalue=6, parent=self)
        self.status.config(text=f"askinteger returned {n!r}")

    def choose_file(self):
        path = filedialog.askopenfilename(
            title="Open leaderboard",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        self.status.config(text=f"Chosen: {path or 'nothing'}")

    def show_rules(self):
        RulesDialog(self)                 # code waits here until closed
        self.status.config(text="Rules dialogue closed")


if __name__ == "__main__":
    DialogueDemo().mainloop()
