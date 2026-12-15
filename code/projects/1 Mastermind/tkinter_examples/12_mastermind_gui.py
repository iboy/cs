"""
12 Mastermind GUI - bringing it together
========================================
A complete, playable Mastermind that uses every idea from 01-11.

  Game          - the RULES only. No tkinter in here at all, so it could be
                  tested on its own or reused with Pygame or a text version.
  BoardCanvas   - a tk.Canvas subclass that knows how to DRAW a game.
  Palette       - a tk.Frame of colour buttons.
  MastermindApp - the tk.Tk window: builds the panels (composition) and
                  handles events, passing them to the Game object.

Controls: click a colour, then click a hole (or press keys 1-6).
          Backspace removes the last peg, Enter checks the guess.

Run: python3 12_mastermind_gui.py
"""
import random
import tkinter as tk
from tkinter import messagebox

COLOURS = ["#e53935", "#fb8c00", "#fdd835", "#43a047", "#1e88e5", "#8e24aa"]
NAMES = ["red", "orange", "yellow", "green", "blue", "purple"]


# ============================================================================
#  MODEL: the rules of the game (no GUI code)
# ============================================================================
class Game:
    def __init__(self, code_length=4, max_guesses=10, n_colours=6,
                 allow_duplicates=True):
        self.code_length = code_length
        self.max_guesses = max_guesses
        self.n_colours = n_colours
        if allow_duplicates:
            self.secret = [random.randrange(n_colours) for _ in range(code_length)]
        else:
            self.secret = random.sample(range(n_colours), code_length)
        self.guesses = []          # list of (guess, (black, white))
        self.current = []          # the guess being built

    # -- building the current guess ----------------------------------------
    def add_peg(self, colour, position=None):
        if self.over:
            return
        if position is None:
            if len(self.current) < self.code_length:
                self.current.append(colour)
        elif position < len(self.current):
            self.current[position] = colour
        elif position == len(self.current):
            self.current.append(colour)

    def remove_peg(self):
        if self.current and not self.over:
            self.current.pop()

    @property
    def guess_complete(self):
        return len(self.current) == self.code_length

    # -- scoring --------------------------------------------------------------
    @staticmethod
    def score(secret, guess):
        """Return (black, white).
        black = right colour, right place
        white = right colour, wrong place (each peg counted once)"""
        black = sum(s == g for s, g in zip(secret, guess))
        common = sum(min(secret.count(c), guess.count(c)) for c in set(guess))
        return black, common - black

    def submit(self):
        if not self.guess_complete or self.over:
            return None
        result = self.score(self.secret, self.current)
        self.guesses.append((self.current, result))
        self.current = []
        return result

    # -- game state -----------------------------------------------------------
    @property
    def won(self):
        return bool(self.guesses) and self.guesses[-1][1][0] == self.code_length

    @property
    def lost(self):
        return not self.won and len(self.guesses) >= self.max_guesses

    @property
    def over(self):
        return self.won or self.lost


# ============================================================================
#  VIEW: widgets that draw the game
# ============================================================================
class BoardCanvas(tk.Canvas):
    HOLE, PAD, ROW_H = 30, 10, 40
    BOARD, EMPTY = "#8d6e63", "#5d4037"

    def __init__(self, parent, game, on_hole_click):
        self.game = game
        width = 40 + game.code_length * (self.HOLE + self.PAD) + 70
        height = (game.max_guesses + 1) * self.ROW_H + 30
        super().__init__(parent, width=width, height=height,
                         bg=self.BOARD, highlightthickness=0)
        self.on_hole_click = on_hole_click
        self.bind("<Button-1>", self.click)

    def row_y(self, row):
        """Row 0 is at the BOTTOM, like a real board."""
        return 30 + (self.game.max_guesses - 1 - row) * self.ROW_H + self.ROW_H

    def peg_x(self, i):
        return 40 + i * (self.HOLE + self.PAD) + self.HOLE / 2

    def circle(self, x, y, r, fill, **kw):
        return self.create_oval(x - r, y - r, x + r, y + r, fill=fill, **kw)

    def draw(self, reveal=False):
        self.delete("all")
        g = self.game
        # secret code row at the top: hidden until the game ends
        self.create_text(18, 25, text="?", fill="white", font=("Helvetica", 14, "bold"))
        for i in range(g.code_length):
            colour = COLOURS[g.secret[i]] if reveal else "#3e2723"
            self.circle(self.peg_x(i), 25, self.HOLE / 2, colour, outline="black")

        for row in range(g.max_guesses):
            y = self.row_y(row)
            active = row == len(g.guesses) and not g.over
            self.create_text(18, y, text=str(row + 1),
                             fill="yellow" if active else "white")
            if row < len(g.guesses):
                pegs, (black, white) = g.guesses[row]
            elif active:
                pegs, black, white = g.current, 0, 0
            else:
                pegs, black, white = [], 0, 0
            for i in range(g.code_length):
                fill = COLOURS[pegs[i]] if i < len(pegs) else self.EMPTY
                self.circle(self.peg_x(i), y, self.HOLE / 2 - (0 if i < len(pegs) else 6),
                            fill, outline="yellow" if active else "black",
                            tags=("hole", f"h{i}") if active else ())
            self.draw_feedback(y, black, white, row < len(g.guesses))

    def draw_feedback(self, y, black, white, scored):
        """Small pegs in a 2-wide grid: black, then white, then empty."""
        x0 = self.peg_x(self.game.code_length - 1) + self.HOLE
        keys = ["black"] * black + ["white"] * white
        for i in range(self.game.code_length):
            fill = keys[i] if i < len(keys) else self.EMPTY
            x = x0 + (i % 2) * 14
            yy = y - 7 + (i // 2) * 14
            self.circle(x, yy, 5, fill, outline="#3e2723" if scored else "")

    def click(self, event):
        item = self.find_withtag("current")
        if item:
            for tag in self.gettags(item[0]):
                if tag.startswith("h") and tag[1:].isdigit():
                    self.on_hole_click(int(tag[1:]))


class Palette(tk.Frame):
    """Six colour buttons; remembers which one is selected."""
    def __init__(self, parent, on_pick):
        super().__init__(parent)
        self.selected = tk.IntVar(value=0)
        self.on_pick = on_pick
        for i, colour in enumerate(COLOURS):
            tk.Radiobutton(self, text=f"{i + 1} {NAMES[i]}", value=i,
                           variable=self.selected, indicatoron=False, width=10,
                           bg=colour, selectcolor=colour, fg="black",
                           highlightbackground=colour,
                           command=lambda n=i: self.on_pick(n)).pack(fill="x", pady=1)


# ============================================================================
#  CONTROLLER: the window that connects the Game to the widgets
# ============================================================================
class MastermindApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Mastermind")
        self.resizable(False, False)
        self.wins = self.played = 0
        self.allow_dupes = tk.BooleanVar(value=True)

        self.side = tk.Frame(self, padx=10, pady=10)
        self.side.grid(row=0, column=1, sticky="n")
        tk.Label(self.side, text="MASTERMIND", font=("Helvetica", 16, "bold")).pack()
        self.status = tk.StringVar()
        tk.Label(self.side, textvariable=self.status, wraplength=140,
                 justify="left", height=3).pack(anchor="w", pady=5)
        self.palette = Palette(self.side, on_pick=self.place_next)
        self.palette.pack(fill="x", pady=5)
        self.check_btn = tk.Button(self.side, text="Check (Enter)", command=self.check)
        self.check_btn.pack(fill="x", pady=(10, 2))
        tk.Button(self.side, text="Undo (Backspace)", command=self.undo).pack(fill="x")
        tk.Checkbutton(self.side, text="Duplicates allowed",
                       variable=self.allow_dupes).pack(anchor="w", pady=(10, 0))
        tk.Button(self.side, text="New game", command=self.new_game).pack(fill="x")
        self.score_lbl = tk.Label(self.side, text="")
        self.score_lbl.pack(pady=5)

        self.bind("<Return>", lambda e: self.check())
        self.bind("<BackSpace>", lambda e: self.undo())
        for i in range(len(COLOURS)):
            self.bind(str(i + 1), lambda e, n=i: self.place_next(n))

        self.board = None
        self.new_game()

    # -- game control -------------------------------------------------------
    def new_game(self):
        self.game = Game(allow_duplicates=self.allow_dupes.get())
        if self.board:
            self.board.destroy()
        self.board = BoardCanvas(self, self.game, on_hole_click=self.place_at)
        self.board.grid(row=0, column=0, padx=10, pady=10)
        self.refresh("Pick colours to make your first guess.")

    def place_next(self, colour):
        self.palette.selected.set(colour)
        self.game.add_peg(colour)
        self.refresh()

    def place_at(self, position):
        self.game.add_peg(self.palette.selected.get(), position)
        self.refresh()

    def undo(self):
        self.game.remove_peg()
        self.refresh()

    def check(self):
        result = self.game.submit()
        if result is None:
            if not self.game.over:
                self.refresh(f"Fill all {self.game.code_length} holes first.")
            return
        black, white = result
        self.refresh(f"{black} black, {white} white")
        if self.game.over:
            self.finish()

    def finish(self):
        self.played += 1
        if self.game.won:
            self.wins += 1
            msg = f"You cracked it in {len(self.game.guesses)} guesses!"
        else:
            code = ", ".join(NAMES[c] for c in self.game.secret)
            msg = f"Out of guesses. The code was {code}."
        self.refresh(msg, reveal=True)
        if messagebox.askyesno("Game over", msg + "\n\nPlay again?"):
            self.new_game()

    # -- view update ----------------------------------------------------------
    def refresh(self, message=None, reveal=False):
        self.board.draw(reveal=reveal or self.game.over)
        if message:
            self.status.set(message)
        self.check_btn.config(state="normal" if self.game.guess_complete else "disabled")
        self.score_lbl.config(text=f"Won {self.wins} of {self.played}")


if __name__ == "__main__":
    MastermindApp().mainloop()
