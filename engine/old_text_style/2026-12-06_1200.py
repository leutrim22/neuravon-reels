import os; os.environ["NEURAVON_THEME"] = "emerald_luxe"
from common import *
TOTAL = 16.0
SITES = ["biznesiyt.al", "dyqani-online.com", "restoranti.mk", "klinika-dentare.al"]

def frame(t):
    img = background(t)
    anim_line(img, t, 0.2, 700, "Website-i yt ra.", F(110, "Black"), WHITE, end=3.2)
    anim_line(img, t, 1.1, 860, "A e di?", F(110, "Black"), RED, end=3.2)
    a = ein(t, 3.3, 0.5) * eout(t, 10.0, 0.4)
    def draw(d):
        x0, y0, x1, y1 = 90, 400, W - 90, 1600
        card_box(d, x0, y0, x1, y1)
        d.text((x0 + 60, y0 + 55), "MailOK", font=F(64, "Black"), fill=WHITE)
        d.text((x0 + 60, y0 + 135), "Monitorim live", font=F(36, "Medium", False), fill=GREY)
        for i, s in enumerate(SITES):
            y = y0 + 240 + i * 135
            down = (i == 0 and t > 5.6)
            blink = 0.6 + 0.4 * abs(math.sin(t * 6)) if down else 1
            c = RED if down else EM
            d.rounded_rectangle((x0 + 45, y, x1 - 45, y + 105), 30, fill=CARD2 if not down else RED_BG)
            d.ellipse((x0 + 80, y + 38, x0 + 110, y + 68), fill=mix(c, blink, CARD2))
            d.text((x0 + 135, y + 28), s, font=F(42, "SemiBold", False), fill=WHITE)
            lab = "Offline" if down else "Online"
            lw = d.textlength(lab, font=F(38, "Bold", False))
            d.text((x1 - 85 - lw, y + 31), lab, font=F(38, "Bold", False), fill=c)
        p = ein(t, 6.6, 0.45)
        if p > 0:
            ny = y1 - 300 + int((1 - p) * 80)
            d.rounded_rectangle((x0 + 45, ny, x1 - 45, ny + 220), 34, fill=(240, 244, 242))
            d.text((x0 + 85, ny + 35), "Alarm nga MailOK", font=F(40, "Black"), fill=(200, 50, 50))
            d.text((x0 + 85, ny + 95), "biznesiyt.al nuk përgjigjet.", font=F(38, "SemiBold", False), fill=(20, 25, 22))
            d.text((x0 + 85, ny + 145), "Të njoftuam në email.", font=F(38, "Medium", False), fill=(70, 80, 75))
    overlay_rgba(img, draw, a)
    anim_line(img, t, 10.2, 680, "MailOK", F(150, "Black"), WHITE, end=12.8)
    anim_line(img, t, 10.6, 880, "Mëso të parin kur diçka prishet.", F(54, "Bold"), EM, end=12.8)
    anim_line(img, t, 11.0, 970, "Ndërtuar nga NEURAVON", F(44, "Medium", False), GREY, end=12.8)
    cta_end(img, t, 13.0, "Na shkruaj në DM")
    chrome(img, t, TOTAL)
    return img
main(frame, TOTAL, "neuravon_2026-12-06_1200")
