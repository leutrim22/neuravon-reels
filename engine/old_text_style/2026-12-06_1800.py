import os; os.environ["NEURAVON_THEME"] = "midnight_aurora"
from common import *
TOTAL = 16.0
STEPS = [("01", "Ideja", "Na tregon çfarë të duhet."), ("02", "Dizajni", "Modern, unik, për markën tënde."),
         ("03", "Ndërtimi", "AI, web dhe automatizim."), ("04", "Lansimi", "Live dhe gati për klientët.")]

def frame(t):
    img = background(t)
    anim_line(img, t, 0.2, 720, "Nga ideja", F(120, "Black"), WHITE, end=3.2)
    anim_line(img, t, 0.9, 870, "te produkti live.", F(90, "Black"), EM, end=3.2)
    a = ein(t, 3.3, 0.4) * eout(t, 11.6, 0.4)
    def draw(d):
        lx, ty, gap = 180, 440, 270
        d.text((110, 300), "Si punojmë", font=F(58, "Black"), fill=WHITE)
        prog = clamp((t - 3.5) / 7.0)
        d.line((lx, ty, lx, ty + gap * 3), fill=CARD3, width=8)
        d.line((lx, ty, lx, ty + gap * 3 * prog), fill=EM, width=8)
        for i, (n, title, desc) in enumerate(STEPS):
            st = 3.6 + i * 1.75
            p = ein(t, st, 0.45)
            y = ty + i * gap
            on = p > 0
            d.ellipse((lx - 34, y - 34, lx + 34, y + 34), fill=EM if on else CARD3)
            d.text((lx - 20, y - 22), n, font=F(34, "Black"), fill=ON_ACCENT if on else GREY)
            if on:
                xo = int((1 - p) * 60)
                al = int(255 * p)
                d.text((lx + 80 + xo, y - 50), title, font=F(70, "Black"), fill=WHITE + (al,))
                d.text((lx + 80 + xo, y + 35), desc, font=F(42, "Medium", False), fill=GREY + (al,))
    overlay_rgba(img, draw, a)
    cta_end(img, t, 12.0, "Fillo projektin — DM")
    chrome(img, t, TOTAL)
    return img
main(frame, TOTAL, "neuravon_2026-12-06_1800")
