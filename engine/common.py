from lib import *

def cta_end(img, t, start, button):
    label_c(img, t, start, 600, "AI engineering studio", GREY)
    anim_line(img, t, start + 0.15, 660, "NEURAVON", F(150, "Black"), WHITE)
    rule_c(img, t, start + 0.5, 860)
    anim_line(img, t, start + 0.5, 890, "Intelligence, engineered.", F(50, "Medium"), EM)
    def cta(d):
        f = F(46, "SemiBold")
        w = d.textlength(button, font=f)
        d.rounded_rectangle(((W - w) / 2 - 56, 1110, (W + w) / 2 + 56, 1214), 52, fill=EM)
        d.text(((W - w) / 2, 1136), button, font=f, fill=ON_ACCENT)
    overlay_rgba(img, cta, ein(t, start + 1.0, 0.6))

def card_box(d, x0, y0, x1, y1, fill=None, outline=None, r=40):
    d.rounded_rectangle((x0, y0, x1, y1), r, fill=CARD if fill is None else fill,
                        outline=EM_D if outline is None else outline, width=2)

def main(frame, total, name):
    import sys
    os.makedirs("./out", exist_ok=True)
    if len(sys.argv) > 1:
        for ts in sys.argv[1:]:
            frame(float(ts)).save(f"./out/prev_{name}_{ts}.jpg", quality=85)
    else:
        render(frame, total, f"../videos/{name}.mp4")
