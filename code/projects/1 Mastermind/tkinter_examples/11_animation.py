"""
11 Animation
============
GUI idea : NEVER use time.sleep() or a while-loop in a GUI: the window
           freezes because mainloop can't run. Instead, schedule the next
           frame with  self.after(milliseconds, method). Each call does a
           little work, then books the next call. That is the game loop.
           Canvas items (ovals, text...) have ids; move them with
           canvas.move(id, dx, dy) or canvas.coords(id, ...).
OOP idea : each moving thing is a Sprite OBJECT with its own position,
           velocity and update() method. The app keeps a list of sprites
           and calls update() on each one every frame: POLYMORPHISM, since
           FallingPeg and Pulse are different classes with the same method.

Run: python3 11_animation.py   (click the canvas to drop pegs)
"""
import random
import tkinter as tk

COLOURS = ["#e53935", "#fb8c00", "#fdd835", "#43a047", "#1e88e5", "#8e24aa"]
WIDTH, HEIGHT = 420, 320
FPS = 60


class Sprite:
    """Base class: anything that is drawn on the canvas and moves."""
    def __init__(self, canvas):
        self.canvas = canvas
        self.alive = True

    def update(self):
        raise NotImplementedError    # each subclass must provide this


class FallingPeg(Sprite):
    """A peg that falls with gravity and bounces off the floor."""
    R = 14

    def __init__(self, canvas, x, y):
        super().__init__(canvas)
        self.vx = random.uniform(-2, 2)
        self.vy = 0.0
        self.bounces = 0
        self.id = canvas.create_oval(x - self.R, y - self.R, x + self.R, y + self.R,
                                     fill=random.choice(COLOURS), outline="black")

    def update(self):
        self.vy += 0.5                                  # gravity
        self.canvas.move(self.id, self.vx, self.vy)
        x1, y1, x2, y2 = self.canvas.coords(self.id)
        if y2 >= HEIGHT and self.vy > 0:                # hit the floor
            self.vy *= -0.7                             # bounce, losing energy
            self.bounces += 1
        if x1 <= 0 or x2 >= WIDTH:                      # hit a wall
            self.vx *= -1
        if self.bounces > 6:                            # settle, then vanish
            self.canvas.delete(self.id)
            self.alive = False


class Pulse(Sprite):
    """Text that grows and fades, like a 'Correct!' message."""
    def __init__(self, canvas, text):
        super().__init__(canvas)
        self.size, self.step = 10, 0
        self.id = canvas.create_text(WIDTH / 2, 40, text=text,
                                     font=("Helvetica", self.size, "bold"))

    def update(self):
        self.step += 1
        self.size = 10 + self.step // 2
        grey = min(255, self.step * 4)                  # fades towards white
        self.canvas.itemconfig(self.id, font=("Helvetica", self.size, "bold"),
                               fill=f"#{grey:02x}{grey:02x}{grey:02x}")
        if self.step > 60:
            self.canvas.delete(self.id)
            self.alive = False


class AnimationApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("11 Animation")
        self.canvas = tk.Canvas(self, width=WIDTH, height=HEIGHT, bg="white")
        self.canvas.pack()
        self.canvas.bind("<Button-1>",
                         lambda e: self.sprites.append(FallingPeg(self.canvas, e.x, e.y)))

        bar = tk.Frame(self)
        bar.pack(fill="x")
        self.pause_btn = tk.Button(bar, text="Pause", command=self.toggle_pause)
        self.pause_btn.pack(side="left")
        tk.Button(bar, text="Show 'CORRECT!'",
                  command=lambda: self.sprites.append(Pulse(self.canvas, "CORRECT!"))
                  ).pack(side="left")
        self.info = tk.Label(bar, text="")
        self.info.pack(side="right")

        self.sprites = []
        self.running = True
        self.tick()                      # start the game loop

    def tick(self):
        """One frame: update every sprite, then book the next frame."""
        if self.running:
            for sprite in self.sprites:
                sprite.update()          # polymorphism: each class moves its own way
            self.sprites = [s for s in self.sprites if s.alive]
            self.info.config(text=f"sprites: {len(self.sprites)}")
        self.after(1000 // FPS, self.tick)

    def toggle_pause(self):
        self.running = not self.running
        self.pause_btn.config(text="Resume" if not self.running else "Pause")


if __name__ == "__main__":
    AnimationApp().mainloop()
