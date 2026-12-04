import os; os.environ["NEURAVON_THEME"] = "graphite_chrome"
from common import *
TOTAL = 16.0
QS = ["Sa kushton?", "Ku ndodheni?", "A jeni hapur sot?", "A keni termin nesër?", "Sa kushton?", "A bëni dërgesa?", "Deri në sa jeni hapur?", "Sa kushton?"]
POS = [(140, 380), (560, 470), (180, 600), (470, 720), (130, 860), (520, 980), (170, 1110), (560, 1230)]

def frame(t):
    img = background(t)
    anim_line(img, t, 0.2, 720, "Sa herë në ditë", F(88, "Black"), WHITE, end=3.2)
    anim_line(img, t, 0.9, 840, "të pyesin të njëjtën gjë?", F(70, "Bold"), EM, end=3.2)
    a = ein(t, 3.2, 0.3) * eout(t, 10.0, 0.4)
    sweep = ein(t, 7.4, 1.0)
    def draw(d):
        f = F(44, "SemiBold", False)
        for i, (q, (x, y)) in enumerate(zip(QS, POS)):
            st = 3.3 + i * 0.45
            p = ein(t, st, 0.3)
            if p <= 0: continue
            w = d.textlength(q, font=f) + 70
            x = min(x, W - 80 - w)
            done = sweep > (i + 1) / (len(QS) + 1)
            fill = EM if done else CARD2
            tc = ON_ACCENT if done else WHITE
            yy = y + int((1 - p) * 30)
            d.rounded_rectangle((x, yy, x + w + (50 if done else 0), yy + 88), 44, fill=fill)
            d.text((x + 35, yy + 18), q, font=f, fill=tc)
            if done:
                cx = x + w + 5
                d.line((cx, yy + 46, cx + 10, yy + 58, cx + 28, yy + 32), fill=ON_ACCENT, width=6)
    overlay_rgba(img, draw, a)
    anim_line(img, t, 7.6, 1440, "AI u përgjigjet të gjithave.", F(62, "Black"), WHITE, end=10.0)
    anim_line(img, t, 8.1, 1530, "Menjëherë. 24/7.", F(54, "Bold"), EM, end=10.0)
    anim_line(img, t, 10.2, 720, "Ti fokusohu te biznesi.", F(78, "Black"), WHITE, end=12.8)
    anim_line(img, t, 10.8, 850, "AI merret me pyetjet.", F(78, "Black"), EM, end=12.8)
    cta_end(img, t, 13.0, "Shkruaj «AI» në DM")
    chrome(img, t, TOTAL)
    return img
main(frame, TOTAL, "neuravon_2026-12-05_1800")
