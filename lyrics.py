import tkinter as tk
import time
import math
import random

LYRICS = [
    {0: "Just one ticket out of your heavy gaze"},
    {4: "I want one ticket off of your carousel"},
    {9: "But you should know that I die slow"},
    {13: "Running through the halls of your haunted home"},
    {18: "And the toughest part is that we both know"},
    {22: "What happened to you"},
    {24: "Why you're out on your own"},
    {28: "Merry Christmas, please don't call"},
    {31: "Merry Christmas, I'm not yours at all"},
    {36: "Merry Christmas, please don't call me"},
    {41: "Please don't call me"},
    {45: "Please don't call me"},
    {49: "Please don't call me"},
]

BOX_W, BOX_H = 300, 250
FONT = ("Helvetica", 22, "bold")
SG_COLOR = "#BA0000"
FG_COLOR = "#FFFFFF"
RISE_SPEED = 57
BOTTOM_SPAWN_OFFSET = 150
MUSIC_NOTE_CHARS = ["♪", "♫", "♬", "♩", "♭", "♯"]
NOTE_FONT_SIZES = [12, 14, 16, 18, 20, 22, 24]

# --- Timing ---
LAST_LYRIC_DURATION = 5.0     # how long the final lyric stays before rising
WINDOW_RISE_SPEED = 220       # px/sec the whole window rises when done
MARGIN = 40                   # keep windows this far from screen edges

# --- Flatten lyrics into a sorted timeline ---
TIMELINE = []
for entry in LYRICS:
    for t, text in entry.items():
        TIMELINE.append((t, text))
TIMELINE.sort(key=lambda x: x[0])


def screen_size(root):
    return root.winfo_screenwidth(), root.winfo_screenheight()


def random_position(root, w, h):
    sw, sh = screen_size(root)
    x = random.randint(MARGIN, max(MARGIN, sw - w - MARGIN))
    y = random.randint(MARGIN, max(MARGIN, sh - h - MARGIN))
    return x, y


class LyricWindow:
    """One window for one lyric. Lives for `lifetime` seconds, then rises off-screen."""

    def __init__(self, root, lyric_text, pos, lifetime):
        self.root = root
        self.lifetime = lifetime
        self.spawn_time = time.time()
        self.rise_started = False
        self.destroyed = False

        self.win = tk.Toplevel(root)
        self.win.overrideredirect(True)   # no title bar / borders, pure floating box
        self.win.configure(bg=SG_COLOR)
        self.win.attributes("-topmost", True)

        self.x, self.y = pos
        self.win.geometry(f"{BOX_W}x{BOX_H}+{self.x}+{self.y}")

        self.canvas = tk.Canvas(
            self.win, width=BOX_W, height=BOX_H,
            bg=SG_COLOR, highlightthickness=0
        )
        self.canvas.pack()

        self.canvas.create_text(
            BOX_W / 2, BOX_H / 2,
            text=lyric_text, fill=FG_COLOR, font=FONT,
            width=BOX_W - 40, justify="center", anchor="center"
        )

        self.notes = []
        self.note_spawn_accum = 0.0
        self.last_frame = time.time()

        self.tick()

    def spawn_note(self):
        char = random.choice(MUSIC_NOTE_CHARS)
        size = random.choice(NOTE_FONT_SIZES)
        x = random.uniform(20, BOX_W - 20)
        y = BOX_H + BOTTOM_SPAWN_OFFSET
        drift = random.uniform(-0.5, 0.5)
        phase = random.uniform(0, math.tau)
        item = self.canvas.create_text(
            x, y, text=char, fill=FG_COLOR,
            font=("Helvetica", size), anchor="center"
        )
        self.notes.append({
            "id": item, "x": x, "y": y,
            "drift": drift, "phase": phase, "t": 0.0,
        })

    def update_notes(self, dt):
        self.note_spawn_accum += dt
        while self.note_spawn_accum >= 0.25:
            self.note_spawn_accum -= 0.25
            self.spawn_note()

        to_remove = []
        for n in self.notes:
            n["t"] += dt
            n["y"] -= RISE_SPEED * dt
            n["x"] += n["drift"] * dt + math.sin(n["phase"] + n["t"] * 2) * 0.3
            self.canvas.coords(n["id"], n["x"], n["y"])
            if n["y"] < -30:
                to_remove.append(n)
        for n in to_remove:
            self.canvas.delete(n["id"])
            self.notes.remove(n)

    def tick(self):
        if self.destroyed:
            return
        now = time.time()
        dt = now - self.last_frame
        self.last_frame = now

        self.update_notes(dt)

        # After lifetime, begin rising the whole window off-screen
        if not self.rise_started and now - self.spawn_time >= self.lifetime:
            self.rise_started = True

        if self.rise_started:
            self.y -= WINDOW_RISE_SPEED * dt
            self.win.geometry(f"{BOX_W}x{BOX_H}+{int(self.x)}+{int(self.y)}")
            # Fully off the top of the screen? Destroy.
            if self.y + BOX_H < 0:
                self.destroy()
                return

        self.win.after(16, self.tick)

    def destroy(self):
        if self.destroyed:
            return
        self.destroyed = True
        try:
            self.win.destroy()
        except tk.TclError:
            pass


def main():
    root = tk.Tk()
    root.withdraw()  # hide the empty root; only Toplevels are visible

    active_windows = []

    def spawn_lyric(text, lifetime):
        pos = random_position(root, BOX_W, BOX_H)
        w = LyricWindow(root, text, pos, lifetime)
        active_windows.append(w)

    # Schedule each lyric to spawn at its timestamp
    for i, (t, text) in enumerate(TIMELINE):
        if i + 1 < len(TIMELINE):
            lifetime = TIMELINE[i + 1][0] - t
        else:
            lifetime = LAST_LYRIC_DURATION
        root.after(int(t * 1000), lambda txt=text, life=lifetime: spawn_lyric(txt, life))

    # Auto-close the app after the last lyric finishes rising
    end_time = TIMELINE[-1][0] + LAST_LYRIC_DURATION + (BOX_H / WINDOW_RISE_SPEED) + 1.0
    root.after(int(end_time * 1000), root.destroy)

    root.mainloop()


if __name__ == "__main__":
    main()