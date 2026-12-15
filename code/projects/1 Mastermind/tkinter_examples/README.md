# Tkinter OOP & GUI examples: Project 1 Mastermind

Self-contained examples that go with the worksheet. Each file runs on its own
with only Python 3 and tkinter (no extra installs, no image files):

    python3 01_windows_and_widgets.py

| File | Topic |
| --- | --- |
| 01_windows_and_widgets.py | `tk.Tk` subclass, Label, Entry, Button, `mainloop` |
| 02_dialogues.py | messagebox, simpledialog, filedialog, custom `Toplevel` dialogue |
| 03_geometry_managers.py | pack vs grid vs place |
| 04_frames_layout.py | Nested frames, padding, sticky, resize weights; composition |
| 05_anchors.py | `anchor` and `sticky` compass points |
| 06_events_and_binding.py | `bind`, event objects, mouse and keys, lambda closures |
| 07_buttons.py | Button, Checkbutton, Radiobutton, disabled state; `PegButton` subclass |
| 08_text.py | Label, Entry, Text, StringVar, fonts, text tags, validation |
| 09_colour.py | Names and hex, colour picker, themes; `Palette` class |
| 10_images.py | `PhotoImage` drawn in code, zoom/subsample, image cache |
| 11_animation.py | Canvas, `after()` game loop, `Sprite` base class and polymorphism |
| 12_mastermind_gui.py | Full playable Mastermind: `Game` (model) separated from the GUI |

If `import tkinter` fails with `No module named '_tkinter'`, your Python was
built without Tk: use the python.org installer, or `brew install python-tk`.
