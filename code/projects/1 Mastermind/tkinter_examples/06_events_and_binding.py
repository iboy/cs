"""
06 Events, Event Handlers and Binding
=====================================
GUI idea : the user's actions are EVENTS. widget.bind("<Event>", handler)
           connects an event to a function (the event HANDLER). tkinter
           calls the handler with an event object describing what happened.
             <Button-1>  left click        <B1-Motion>  drag
             <Enter>     mouse arrives     <Leave>      mouse leaves
             <Key>       any key           <Return>     Enter key
             <Double-Button-1>             <MouseWheel>
           bind_all / self.bind on the root catches keys anywhere.
OOP idea : handlers are METHODS (they can use self). A lambda lets you
           pass extra data, e.g. which peg was clicked.

Run: python3 06_events_and_binding.py
"""
import tkinter as tk

COLOURS = ["red", "orange", "yellow", "green", "blue", "purple"]


class EventDemo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("06 Events and Binding")
        self.geometry("420x330")

        self.log = tk.Label(self, text="Do something...", fg="blue", height=2)
        self.log.pack(fill="x")

        # 1) Clicking cycles a peg's colour. lambda passes WHICH peg.
        row = tk.Frame(self)
        row.pack(pady=10)
        self.pegs = []
        for i in range(4):
            peg = tk.Label(row, bg="grey", width=4, height=2, relief="raised")
            peg.grid(row=0, column=i, padx=4)
            peg.colour_index = -1                       # store state on the widget
            peg.bind("<Button-1>", lambda e, p=peg: self.next_colour(p))
            peg.bind("<Button-3>", lambda e, p=peg: self.clear_peg(p))   # right-click
            peg.bind("<Button-2>", lambda e, p=peg: self.clear_peg(p))   # macOS right-click
            peg.bind("<Enter>", lambda e, n=i: self.say(f"Mouse over peg {n + 1}"))
            self.pegs.append(peg)

        # 2) A canvas that reports mouse position and lets you drag
        self.canvas = tk.Canvas(self, width=380, height=150, bg="white")
        self.canvas.pack()
        self.dot = self.canvas.create_oval(180, 65, 200, 85, fill="red")
        self.canvas.bind("<Motion>", self.on_motion)
        self.canvas.bind("<B1-Motion>", self.on_drag)

        # 3) Keyboard: bound to the whole window
        self.bind("<Key>", self.on_key)
        self.bind("<Return>", lambda e: self.say("Enter pressed: check guess!"))
        self.bind("<Escape>", lambda e: self.destroy())

    # ---- handlers -------------------------------------------------------
    def say(self, message):
        self.log.config(text=message)

    def next_colour(self, peg):
        peg.colour_index = (peg.colour_index + 1) % len(COLOURS)
        peg.config(bg=COLOURS[peg.colour_index])
        self.say(f"Peg is now {COLOURS[peg.colour_index]}")

    def clear_peg(self, peg):
        peg.colour_index = -1
        peg.config(bg="grey")
        self.say("Peg cleared (right-click)")

    def on_motion(self, event):
        self.say(f"Mouse at x={event.x}, y={event.y}")

    def on_drag(self, event):
        self.canvas.coords(self.dot, event.x - 10, event.y - 10,
                           event.x + 10, event.y + 10)
        self.say(f"Dragging to ({event.x}, {event.y})")

    def on_key(self, event):
        # keys 1-6 colour the first grey peg
        if event.char and event.char in "123456":
            for peg in self.pegs:
                if peg.colour_index == -1:
                    peg.colour_index = int(event.char) - 1
                    peg.config(bg=COLOURS[peg.colour_index])
                    break
        self.say(f"Key: char={event.char!r} keysym={event.keysym}")


if __name__ == "__main__":
    EventDemo().mainloop()
