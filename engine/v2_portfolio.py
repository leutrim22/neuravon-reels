import sys
from lib import *

TOTAL = 16.0
PROJ = [
    ("MailOK", "Monitorim website-sh 24/7", "SaaS"),
    ("FlyEsim", "eSIM për udhëtarë", "Produkt live"),
    ("LBauto24", "Treg makinash për Ballkanin", "Marketplace"),
    ("Orihost", "Hosting i shpejtë & i sigurt", "Infrastrukturë"),
    ("GrowthX", "Website për agjenci dixhitale", "Web"),
]
S0, STEP = 3.4, 1.6

def card(img, t, i, name, desc, tag):
    st = S0 + i * STEP
    en = st + STEP
    if t < st - 0.1 or t > en + 0.4: return
    pin = ein(t, st, 0.45)
    pout = ease((t - (en - 0.05)) / 0.4)
    dx = int((1 - pin) * 700 - pout * 700)
    a = pin * (1 - pout)
    def draw(d):
        x0, y0, x1, y1 = 110 + dx, 620, W - 110 + dx, 1300
        d.rounded_rectangle((x0, y0, x1, y1), 48, fill=(13, 20, 17), outline=EM_D, width=3)
        d.text((x0 + 70, y0 + 70), f"0{i+1} / 05", font=F(34, "Medium", False), fill=GREY)
        tw = d.textlength(tag, font=F(30, "SemiBold", False))
        d.rounded_rectangle((x1 - 70 - tw - 40, y0 + 62, x1 - 70, y0 + 118), 28, outline=EM, width=3)
        d.text((x1 - 70 - tw - 20, y0 + 70), tag, font=F(30, "SemiBold", False), fill=EM)
        d.text((x0 + 70, y0 + 230), name, font=F(150, "Black"), fill=WHITE)
        for k, l in enumerate(wrap(desc, F(52, "Medium"), x1 - x0 - 140)):
            d.text((x0 + 70, y0 + 450 + k * 66), l, font=F(52, "Medium"), fill=GREY)
        d.rectangle((x0 + 70, y1 - 90, x0 + 70 + 160 * ein(t, st + 0.2, 0.8), y1 - 84), fill=EM)
    overlay_rgba(img, draw, a)

def frame(t):
    img = background(t)
    anim_line(img, t, 0.2, 700, "Ke një ide?", F(140, "Black"), WHITE, end=3.3)
    anim_line(img, t, 1.0, 900, "Ne e kthejmë në", F(74, "Bold"), GREY, end=3.3)
    anim_line(img, t, 1.4, 1000, "produkt real.", F(74, "Bold"), EM, end=3.3)
    anim_line(img, t, S0, 420, "Ndërtuar nga NEURAVON", F(50, "SemiBold"), EM, end=S0 + 5 * STEP + 0.2)
    for i, p in enumerate(PROJ): card(img, t, i, *p)
    t3 = S0 + 5 * STEP + 0.4   # ~11.8
    anim_line(img, t, t3, 640, "Agjentë AI", F(96, "Black"), WHITE, end=13.3)
    anim_line(img, t, t3 + 0.3, 780, "Website 3D", F(96, "Black"), WHITE, end=13.3)
    anim_line(img, t, t3 + 0.6, 920, "Automatizim", F(96, "Black"), EM, end=13.3)
    anim_line(img, t, 13.4, 700, "NEURAVON", F(140, "Black"), WHITE)
    anim_line(img, t, 13.8, 880, "Intelligence, engineered.", F(56, "Medium"), EM)
    def cta(d):
        s = "Na shkruaj në DM"
        f = F(54, "Bold")
        w = d.textlength(s, font=f)
        d.rounded_rectangle(((W - w) / 2 - 50, 1120, (W + w) / 2 + 50, 1230), 55, fill=EM)
        d.text(((W - w) / 2, 1144), s, font=f, fill=BG)
    overlay_rgba(img, cta, ein(t, 14.3, 0.5))
    chrome(img, t, TOTAL)
    return img

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]:
            frame(float(ts)).save(f"./out/prev_v2_{ts}.jpg", quality=85)
    else:
        render(frame, TOTAL, "./out/neuravon_reel_02_projektet.mp4")
