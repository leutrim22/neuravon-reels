from lib import *

def cta_end(img, t, start, button):
    anim_line(img, t, start, 700, "NEURAVON", F(140, "Black"), WHITE)
    anim_line(img, t, start + 0.4, 880, "Intelligence, engineered.", F(56, "Medium"), EM)
    def cta(d):
        f = F(54, "Bold")
        w = d.textlength(button, font=f)
        d.rounded_rectangle(((W - w) / 2 - 50, 1120, (W + w) / 2 + 50, 1230), 55, fill=EM)
        d.text(((W - w) / 2, 1144), button, font=f, fill=BG)
    overlay_rgba(img, cta, ein(t, start + 0.9, 0.5))

def card_box(d, x0, y0, x1, y1, fill=(13, 20, 17), outline=EM_D):
    d.rounded_rectangle((x0, y0, x1, y1), 44, fill=fill, outline=outline, width=3)

def main(frame, total, name):
    import sys, os
    os.makedirs("./out", exist_ok=True)
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]:
            frame(float(ts)).save(f"./out/prev_{name}_{ts}.jpg", quality=85)
    else:
        render(frame, total, f"../videos/{name}.mp4")
