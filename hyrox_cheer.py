"""
GO GO GO! - a little Hyrox cheer animation.
Run it with:  python hyrox_cheer.py "Name"
(Uses only tkinter, which comes with Python - nothing to install.)
Press Esc or close the window to quit.
"""
import math
import sys
import tkinter as tk

# Pass a name on the command line, or edit the default here.
NAME = sys.argv[1] if len(sys.argv) > 1 else "IMAAD"

W = H = 360      # drawing space
K = 1.5          # window zoom
T = math.tau
S, A = math.sin, abs

root = tk.Tk()
root.title("GO GO GO!")
root.resizable(False, False)
c = tk.Canvas(root, width=W * K, height=H * K, highlightthickness=0)
c.pack()
root.bind("<Escape>", lambda e: root.destroy())


# ---------- tiny drawing helpers (all coordinates are in 360x360 space) ----------
def oval(x, y, rx, ry, fill):
    c.create_oval((x - rx) * K, (y - ry) * K, (x + rx) * K, (y + ry) * K, fill=fill, outline="")

def circ(x, y, r, fill):
    oval(x, y, r, r, fill)

def ring(x, y, r, w, col):
    c.create_oval((x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K, outline=col, width=w * K)

def line(x1, y1, x2, y2, w, col):
    c.create_line(x1 * K, y1 * K, x2 * K, y2 * K, width=w * K, fill=col, capstyle="round")

def rrect(x, y, w, h, r, fill):
    pts = [x + r, y, x + w - r, y, x + w, y, x + w, y + r, x + w, y + h - r, x + w, y + h,
           x + w - r, y + h, x + r, y + h, x, y + h, x, y + h - r, x, y + r, x, y]
    c.create_polygon([p * K for p in pts], smooth=True, fill=fill, outline="")

def chord(x, y, r, start, extent, fill, outline=""):
    c.create_arc((x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K, start=start,
                 extent=extent, style="chord", fill=fill, outline=outline, width=2)

def mix(c1, c2, a):
    p = lambda h, i: int(h[i:i + 2], 16)
    return "#%02x%02x%02x" % tuple(int(p(c1, i) * a + p(c2, i) * (1 - a)) for i in (1, 3, 5))

def pom(x, y, col, t):
    for k in range(10):
        a = k / 10 * T + t * T
        circ(x + math.cos(a) * 11, y + math.sin(a) * 11, 6, col)
    circ(x, y, 10, col)


# ---------- the two characters ----------
def girl(t):
    x = 95
    hy = 160 - A(S(T * t)) * 14
    skin = "#fde6dc"
    oval(x, hy + 16, 37, 50, "#111")                       # long black hair (back)
    line(x - 10, hy + 88, x - 12, hy + 138, 13, "#222")    # legs
    line(x + 10, hy + 88, x + 12, hy + 138, 13, "#222")
    rrect(x - 25, hy + 134, 22, 10, 5, "#ffffff")          # shoes
    rrect(x + 3, hy + 134, 22, 10, 5, "#ffffff")
    rrect(x - 24, hy + 30, 48, 58, 16, "#ff5fa2")          # top
    rrect(x - 6, hy + 22, 12, 12, 4, skin)                 # neck
    w = 0.35 * S(T * t * 2)
    sy = hy + 42
    a1, a2 = -math.pi * 0.75 + w, -math.pi * 0.25 - w      # waving arms
    e1 = (x - 20 + 52 * math.cos(a1), sy + 52 * math.sin(a1))
    e2 = (x + 20 + 52 * math.cos(a2), sy + 52 * math.sin(a2))
    line(x - 20, sy, e1[0], e1[1], 10, skin)
    line(x + 20, sy, e2[0], e2[1], 10, skin)
    pom(e1[0], e1[1], "#ffd400", t)
    pom(e2[0], e2[1], "#2ec4e6", t)
    circ(x, hy, 31, skin)                                  # head
    for s in (-1, 1):
        ex, ey = x + s * 12, hy + 3
        oval(ex, ey, 7, 8, "#fff")                         # big blue eyes
        circ(ex, ey, 5.5, "#3a8fe0")
        circ(ex, ey, 2.6, "#111")
        circ(ex - 1.8, ey - 2.2, 1.6, "#fff")
        line(ex - 7, ey - 6, ex + s * 5, ey - 9, 2, "#111")        # lashes
        line(ex - 6, ey - 14, ex + 6, ey - 15 - s * 2, 2.4, "#111")  # brows
        circ(x + s * 21, hy + 15, 5, "#fbc4cc")            # blush
    chord(x, hy + 11, 11, 198, 144, "#b3213f")             # open smile
    chord(x, hy, 32, 0, 180, "#111")                       # black fringe
    oval(x - 31, hy + 8, 6, 22, "#111")
    oval(x + 31, hy + 8, 6, 22, "#111")


def boy(t):
    x = 265
    hy = 160 - A(S(T * t * 2)) * 8
    ph = S(T * t * 2)
    skin = "#b8794d"
    for s in (1, -1):                                      # running legs
        a = 0.6 * ph * s
        hx, hp = x + s * 10, hy + 88
        ex, ey = hx + 55 * S(a), hp + 55 * math.cos(a)
        line(hx, hp, ex, ey, 14, "#1e1e2a")
        rrect(ex - 12, ey - 2, 24, 10, 5, "#ff5a36")
    rrect(x - 26, hy + 30, 52, 60, 14, "#ffd400")          # HYROX tee
    c.create_text(x * K, (hy + 62) * K, text="HYROX", fill="#111", font=("Arial", int(11 * K), "bold"))
    rrect(x - 26, hy + 78, 52, 22, 8, "#1e1e2a")           # shorts
    for s in (1, -1):                                      # pumping arms
        a = -0.9 * ph * s
        sx, sy = x + s * 27, hy + 42
        line(sx, sy, sx + s * 6 + 38 * S(a), sy + 38 * math.cos(a), 11, skin)
    rrect(x - 6, hy + 22, 12, 12, 4, skin)
    circ(x - 30, hy + 3, 6, skin)
    circ(x + 30, hy + 3, 6, skin)
    circ(x, hy, 31, skin)
    chord(x, hy, 32, 0, 180, "#141414")                    # dark hair
    rrect(x - 32, hy - 14, 64, 8, 3, "#e63946")            # red headband
    for s in (-1, 1):                                      # glasses
        circ(x + s * 12, hy + 4, 3, "#111")
        ring(x + s * 12, hy + 4, 10, 2.5, "#111")
        line(x + s * 5, hy - 4, x + s * 18, hy - 6, 2.5, "#111")
    line(x - 2, hy + 4, x + 2, hy + 4, 2.5, "#111")
    chord(x, hy + 14, 11, 198, 144, "#ffffff", "#5a1f1f")  # big grin
    for k in range(2):                                     # sweat drops
        p = (t * 2 + k / 2) % 1
        circ(x + 38 + p * 8, hy - 22 + p * 30, 3, mix("#50aaff", "#ffc8a0", 1 - p))


# ---------- the scene ----------
def draw(t):
    for i in range(40):                                    # sunny gradient sky
        col = mix("#ffe08a", "#ffb3a0", 1 - i / 39)
        c.create_rectangle(0, i * 8 * K, W * K, (i + 1) * 8 * K + 1, fill=col, outline="")
    circ(300, 60, 26, "#fff1d0")
    c.create_rectangle(0, 300 * K, W * K, H * K, fill="#34344a", outline="")
    off = (t * 60) % 60                                    # scrolling track lines
    for i in range(-1, 8):
        c.create_rectangle((i * 60 - off + 10) * K, 314 * K, (i * 60 - off + 42) * K, 318 * K,
                           fill="#ffd400", outline="")
    boy(t)
    girl(t)
    for k in range(3):                                     # hearts flying to him
        p = (t + k / 3) % 1
        a = S(p * math.pi)
        if a > 0.15:
            c.create_text((140 + p * 90) * K, (150 - p * 50 + S(p * T * 2) * 8) * K, text="\u2665",
                          fill=mix("#ff3d6e", "#ffc8a0", a), font=("Arial", int(22 * K)))
    size = int(40 * K * (1 + 0.07 * A(S(T * t * 2))))      # pulsing banner
    for dx, dy in [(-3, 0), (3, 0), (0, -3), (0, 3), (-2, -2), (2, 2), (-2, 2), (2, -2)]:
        c.create_text(W / 2 * K + dx * K, 58 * K + dy * K, text="GO GO GO!", fill="#ffffff",
                      font=("Arial", size, "bold"))
    c.create_text(W / 2 * K, 58 * K, text="GO GO GO!", fill="#ff3d6e", font=("Arial", size, "bold"))
    msg = "YOU\u2019VE GOT THIS" + (", " + NAME.upper() if NAME else "") + "!"
    fs = int(22 * K * min(1, 22 / len(msg)))
    c.create_text(W / 2 * K, 340 * K, text=msg, fill="#ffd400", font=("Arial", fs, "bold"))


frame = [0]

def tick():
    c.delete("all")
    draw((frame[0] % 60) / 60)
    frame[0] += 1
    root.after(40, tick)

tick()
root.mainloop()

