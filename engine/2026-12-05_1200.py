import os; os.environ["NEURAVON_THEME"] = "ivory_editorial"
from common import *
TOTAL = 16.0
BAD = ["Klientët shkojnë te konkurrenca", "S'ka rezervime online", "Biznesi duket i vjetër"]
GOOD = ["Dukesh profesional", "Rezervime 24/7", "Website 3D që mbahet mend"]

def icon(d, x, y, ok):
    if ok:
        d.ellipse((x, y, x + 52, y + 52), fill=EM)
        d.line((x + 13, y + 27, x + 23, y + 37, x + 40, y + 16), fill=ON_ACCENT, width=7)
    else:
        d.ellipse((x, y, x + 52, y + 52), fill=RED_BG)
        d.line((x + 16, y + 16, x + 36, y + 36), fill=RED, width=7)
        d.line((x + 36, y + 16, x + 16, y + 36), fill=RED, width=7)

def block(img, t, st, en, title, items, ok):
    a = ein(t, st, 0.45) * eout(t, en, 0.4)
    if a <= 0: return
    def draw(d):
        x0, y0, x1, y1 = 100, 560, W - 100, 1360
        card_box(d, x0, y0, x1, y1, outline=EM if ok else RED)
        d.text((x0 + 60, y0 + 60), title, font=F(64, "Black"), fill=EM if ok else RED)
        for i, s in enumerate(items):
            p = ein(t, st + 0.4 + i * 0.45, 0.35)
            if p <= 0: continue
            y = y0 + 220 + i * 170 + int((1 - p) * 25)
            icon(d, x0 + 60, y, ok)
            for k, l in enumerate(wrap(s, F(46, "SemiBold"), x1 - x0 - 220)):
                d.text((x0 + 140, y - 2 + k * 56), l, font=F(46, "SemiBold"), fill=WHITE)
    overlay_rgba(img, draw, a)

def frame(t):
    img = background(t)
    anim_line(img, t, 0.2, 720, "Të kërkojnë në Google…", F(80, "Black"), WHITE, end=3.2)
    anim_line(img, t, 1.2, 860, "…dhe nuk të gjejnë.", F(80, "Black"), EM, end=3.2)
    block(img, t, 3.3, 6.6, "PA WEBSITE", BAD, False)
    block(img, t, 6.7, 10.0, "ME NEURAVON", GOOD, True)
    anim_line(img, t, 10.2, 700, "Website 3D + AI", F(104, "Black"), EM, end=12.8)
    anim_line(img, t, 10.7, 860, "Gati për klientët e tu.", F(64, "Bold"), WHITE, end=12.8)
    cta_end(img, t, 13.0, "Shkruaj «WEB» në DM")
    chrome(img, t, TOTAL)
    return img
main(frame, TOTAL, "neuravon_2026-12-05_1200")
