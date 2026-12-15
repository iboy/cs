"""
01 Windows and Widgets
======================
GUI idea : every tkinter program has ONE root window (tk.Tk) and runs an
           event loop (mainloop) that waits for the user to do something.
           Widgets (Label, Entry, Button...) are created with a PARENT,
           then placed on screen with a geometry manager (here: pack).
OOP idea : the whole app is a class that INHERITS from tk.Tk, so
           "self" IS the window. Widgets are stored as attributes so any
           method can reach them later.

Run: python3 01_windows_and_widgets.py
"""
import tkinter as tk


class HelloApp(tk.Tk):                     # HelloApp "is a" Tk window
    def __init__(self):
        super().__init__()                 # run tk.Tk's own constructor first

        # --- window settings -------------------------------------------
        self.title("01 Windows and Widgets")
        self.geometry("360x220")           # width x height in pixels
        self.resizable(False, False)       # stop the user resizing

        # --- widgets: create (parent first), then place ----------------
        self.heading = tk.Label(self, text="Welcome to Mastermind",
                                font=("Helvetica", 16, "bold"))
        self.heading.pack(pady=10)

        self.prompt = tk.Label(self, text="What is your name?")
        self.prompt.pack()

        self.name_entry = tk.Entry(self, width=20)
        self.name_entry.pack(pady=5)
        self.name_entry.focus_set()        # cursor starts in the box

        self.greet_button = tk.Button(self, text="Say hello",
                                      command=self.greet)
        self.greet_button.pack(pady=5)

        self.output = tk.Label(self, text="")
        self.output.pack()

    # --- methods ---------------------------------------------------------
    def greet(self):
        """Called by the button. Reads one widget and updates another."""
        name = self.name_entry.get().strip() or "codebreaker"
        self.output.config(text=f"Hello, {name}! Ready to crack the code?")


if __name__ == "__main__":
    app = HelloApp()   # build the window (an object)
    app.mainloop()     # hand control to tkinter's event loop
