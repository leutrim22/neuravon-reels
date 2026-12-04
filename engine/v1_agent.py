import sys
from lib import *

TOTAL = 17.0

MSGS = [  # (time, side, text)
    (4.0, "user", "Përshëndetje! A keni termin të lirë nesër?"),
    (5.6, "ai",   "Po! Kemi të lirë në 10:00 dhe 14:30. Cilin preferoni?"),
    (7.4, "user", "10:00 ju lutem"),
    (8.6, "ai",   "U rezervua. Ju kemi dërguar konfirmimin në WhatsApp."),
]

def phone(img, t):
    a = ein(t, 3.2, 0.6) * eout(t, 10.6, 0.5)
    if a <= 0: return
    slide = int((1 - ein(t, 3.2, 0.6)) * 120)
    x0, y0, x1, y1 = 150, 330 + slide, W - 150, 1650 + slide
    def draw(d):
        d.rounded_rectangle((x0, y0, x1, y1), 70, fill=(12, 17, 15), outline=(40, 60, 50), width=4)
        d.rounded_rectangle((x0 + 20, y0 + 20, x1 - 20, y0 + 170), 52, fill=(17, 25, 21))
        d.ellipse((x0 + 50, y0 + 55, x0 + 130, y0 + 135), fill=EM)
        d.text((x0 + 72, y0 + 67), "AI", font=F(38, "Black"), fill=BG)
        d.text((x0 + 155, y0 + 55), "NEURAVON Agent", font=F(38, "Bold"), fill=WHITE)
        d.ellipse((x0 + 157, y0 + 115, x0 + 171, y0 + 129), fill=EM)
        d.text((x0 + 182, y0 + 105), "online · 24/7", font=F(28, "Medium", False), fill=EM)
        y = y0 + 220
        bf = F(34, "Medium", False)
        maxw = (x1 - x0) - 220
        for (ts, side, s) in MSGS:
            # typing dots before ai message
            if side == "ai" and ts - 0.9 <= t < ts:
                bx = x0 + 45
                d.rounded_rectangle((bx, y, bx + 150, y + 80), 36, fill=(24, 36, 30))
                for k in range(3):
                    ph = (t * 3 + k * 0.33) % 1
                    r = 9 + 4 * (1 - abs(ph * 2 - 1))
                    cx = bx + 45 + k * 30
                    d.ellipse((cx - r, y + 40 - r, cx + r, y + 40 + r), fill=GREY)
            if t < ts: break
            p = ein(t, ts, 0.35)
            lines = wrap(s, bf, maxw)
            lw = max(d.textlength(l, font=bf) for l in lines)
            bh = 30 + 46 * len(lines)
            bw = lw + 60
            if side == "user":
                bx = x1 - 45 - bw; fill = EM; tc = BG
            else:
                bx = x0 + 45; fill = (24, 36, 30); tc = WHITE
            yy = y + int((1 - p) * 30)
            d.rounded_rectangle((bx, yy, bx + bw, yy + bh), 34, fill=fill)
            for i, l in enumerate(lines):
                d.text((bx + 30, yy + 14 + i * 46), l, font=bf, fill=tc)
            y += bh + 30
    overlay_rgba(img, draw, a)

def frame(t):
    img = background(t)
    # Scene 1 hook 0-3.2
    anim_line(img, t, 0.2, 640, "Ora 02:47.", F(130, "Black"), EM, end=3.1)
    anim_line(img, t, 0.9, 820, "Një klient të shkruan.", F(72, "Bold"), WHITE, end=3.1)
    anim_line(img, t, 1.7, 940, "Kush i përgjigjet?", F(72, "Bold"), GREY, end=3.1)
    # Scene 2 chat 3.2-10.6
    phone(img, t)
    # Scene 3 stat 10.8-13.8
    anim_line(img, t, 10.9, 600, "24/7", F(300, "Black"), EM, end=13.8)
    anim_line(img, t, 11.4, 960, "Agjent AI që nuk fle kurrë.", F(66, "Bold"), WHITE, end=13.8)
    anim_line(img, t, 11.9, 1060, "Përgjigjet · Rezervon · Shet", F(48, "Medium", False), GREY, end=13.8)
    # Scene 4 CTA 14-17
    anim_line(img, t, 14.0, 700, "NEURAVON", F(140, "Black"), WHITE)
    anim_line(img, t, 14.4, 880, "Intelligence, engineered.", F(56, "Medium"), EM)
    a = ein(t, 15.0, 0.5)
    def cta(d):
        s = "Shkruaj «AI» në DM"
        f = F(54, "Bold")
        w = d.textlength(s, font=f)
        d.rounded_rectangle(((W - w) / 2 - 50, 1120, (W + w) / 2 + 50, 1230), 55, fill=EM)
        d.text(((W - w) / 2, 1144), s, font=f, fill=BG)
    overlay_rgba(img, cta, a)
    chrome(img, t, TOTAL)
    return img

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]:
            frame(float(ts)).save(f"./out/prev_v1_{ts}.jpg", quality=85)
    else:
        render(frame, TOTAL, "./out/neuravon_reel_01_agjent_ai.mp4")
