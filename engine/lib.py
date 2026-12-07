"""NEURAVON reel engine – premium themes.

Pick a theme BEFORE importing:  import os; os.environ["NEURAVON_THEME"] = "noir_gold"
Themes: noir_gold, ivory_editorial, midnight_aurora, graphite_chrome, emerald_luxe
Tokens every script should use: BG, WHITE (main text), GREY (muted text), EM (accent),
EM_D (hairline/border), CARD, CARD2, CARD3 (surfaces, light→stronger), ON_ACCENT (text on accent).
"""
import math, random, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/opentype/inter/"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"

THEMES = {
    "noir_gold": dict(bg=(9, 9, 10), fg=(242, 236, 226), muted=(150, 142, 130), accent=(201, 169, 110),
                      border=(70, 60, 45), card=(20, 19, 18), card2=(30, 28, 25), card3=(44, 40, 34),
                      on_accent=(14, 12, 10), serif=True, frame=True, look="spot",
                      glow=[(0.5, 0.30, 760, (58, 46, 28))]),
    "ivory_editorial": dict(bg=(241, 236, 227), fg=(18, 18, 17), muted=(110, 104, 96), accent=(26, 77, 60),
                            border=(196, 188, 175), card=(250, 247, 241), card2=(232, 226, 215), card3=(222, 214, 200),
                            on_accent=(245, 241, 233), serif=True, frame=True, look="paper", glow=[]),
    "midnight_aurora": dict(bg=(6, 7, 18), fg=(240, 242, 255), muted=(150, 156, 190), accent=(140, 170, 255),
                            border=(60, 66, 110), card=(18, 20, 40), card2=(28, 31, 60), card3=(40, 44, 82),
                            on_accent=(8, 10, 26), serif=False, frame=False, look="aurora",
                            glow=[(0.15, 0.22, 620, (44, 30, 104)), (0.9, 0.45, 560, (10, 58, 96)),
                                  (0.35, 0.88, 620, (64, 18, 70))]),
    "graphite_chrome": dict(bg=(12, 13, 16), fg=(228, 231, 236), muted=(130, 136, 148), accent=(128, 170, 255),
                            border=(58, 62, 72), card=(22, 24, 29), card2=(32, 35, 42), card3=(46, 50, 60),
                            on_accent=(245, 248, 255), serif=False, frame=False, look="sweep",
                            glow=[(0.8, 0.15, 700, (34, 40, 58))]),
    "emerald_luxe": dict(bg=(3, 12, 9), fg=(236, 244, 240), muted=(128, 150, 140), accent=(62, 224, 160),
                         border=(30, 70, 55), card=(10, 24, 19), card2=(16, 34, 27), card3=(24, 48, 38),
                         on_accent=(3, 14, 10), serif=True, frame=False, look="spot",
                         glow=[(0.5, 0.38, 720, (10, 70, 50))]),
    "ember_orange": dict(bg=(12, 8, 6), fg=(250, 244, 238), muted=(170, 150, 135), accent=(255, 138, 61),
                         border=(80, 48, 30), card=(24, 16, 12), card2=(36, 24, 17), card3=(52, 34, 24),
                         on_accent=(20, 10, 4), serif=False, frame=False, look="spot",
                         glow=[(0.5, 0.32, 700, (90, 40, 12))]),
    "crimson_noir": dict(bg=(10, 6, 8), fg=(250, 242, 244), muted=(170, 140, 148), accent=(255, 84, 104),
                         border=(80, 34, 42), card=(22, 12, 15), card2=(34, 18, 22), card3=(50, 26, 32),
                         on_accent=(255, 245, 247), serif=False, frame=False, look="spot",
                         glow=[(0.5, 0.30, 700, (88, 18, 32))]),
    "violet_neon": dict(bg=(9, 6, 16), fg=(246, 242, 255), muted=(160, 150, 190), accent=(190, 128, 255),
                        border=(66, 46, 106), card=(20, 14, 36), card2=(30, 22, 54), card3=(44, 32, 76),
                        on_accent=(14, 6, 28), serif=False, frame=False, look="aurora",
                        glow=[(0.2, 0.25, 640, (70, 24, 110)), (0.85, 0.6, 560, (30, 20, 90))]),
    "arctic_cyan": dict(bg=(4, 10, 14), fg=(238, 250, 255), muted=(130, 160, 172), accent=(64, 220, 255),
                        border=(24, 66, 84), card=(10, 22, 30), card2=(16, 32, 42), card3=(24, 46, 60),
                        on_accent=(2, 16, 22), serif=False, frame=False, look="sweep",
                        glow=[(0.8, 0.18, 700, (10, 60, 84))]),
}
THEME = os.environ.get("NEURAVON_THEME", "emerald_luxe")
TH = THEMES[THEME]
BG, WHITE, GREY, EM, EM_D = TH["bg"], TH["fg"], TH["muted"], TH["accent"], TH["border"]
CARD, CARD2, CARD3, ON_ACCENT = TH["card"], TH["card2"], TH["card3"], TH["on_accent"]
LIGHT = sum(BG) > 400
RED = (196, 60, 52) if LIGHT else (238, 96, 88)
RED_BG = (240, 214, 208) if LIGHT else (52, 22, 22)

_fc = {}
def F(size, w="Bold", disp=True):
    """Black/ExtraBold display weights become the serif in serif themes."""
    k = (size, w, disp)
    if k in _fc: return _fc[k]
    if TH["serif"] and disp and w in ("Black", "ExtraBold"):
        f = ImageFont.truetype(LORA, size)
        f.set_variation_by_axes([600 if w == "ExtraBold" else 700])
    else:
        f = ImageFont.truetype(FD + ("InterDisplay-" if disp else "Inter-") + w + ".otf", size)
    _fc[k] = f
    return f

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x):
    x = clamp(x); return 1 - (1 - x) ** 4
def ein(t, start, dur=0.6): return ease((t - start) / dur)
def eout(t, end, dur=0.4): return 1 - ease((t - (end - dur)) / dur)
def mix(c, a, base=None):
    base = BG if base is None else base
    return tuple(int(base[i] + (c[i] - base[i]) * clamp(a)) for i in range(3))

# ---------- background: built once, then slow drift + grain ----------
PAD = 160
_bgs = None
def _build_bg():
    BW, BH = W + PAD * 2, H + PAD * 2
    img = Image.new("RGB", (BW, BH), BG)
    d = ImageDraw.Draw(img)
    for (fx, fy, r, c) in TH["glow"]:
        cx, cy = fx * BW, fy * BH
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c)
    img = img.filter(ImageFilter.GaussianBlur(240 if TH["look"] != "aurora" else 200))
    if TH["look"] == "sweep":
        lay = Image.new("L", (BW, BH), 0)
        ImageDraw.Draw(lay).polygon([(BW * 0.55, 0), (BW * 0.75, 0), (BW * 0.25, BH), (BW * 0.05, BH)], fill=26)
        lay = lay.filter(ImageFilter.GaussianBlur(120))
        img = Image.composite(Image.new("RGB", (BW, BH), (210, 220, 240)), img, lay)
    # vignette
    vig = Image.new("L", (BW, BH), 0)
    ImageDraw.Draw(vig).ellipse((-BW * 0.25, -BH * 0.1, BW * 1.25, BH * 1.1), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(260))
    dark = Image.new("RGB", (BW, BH), tuple(int(c * (0.9 if LIGHT else 0.35)) for c in BG))
    img = Image.composite(img, dark, vig)
    out = []
    rnd = random.Random(3)
    for k in range(3):
        n = Image.effect_noise((BW, BH), 40).point(lambda v: v)
        g = Image.merge("RGB", (n, n, n))
        out.append(Image.blend(img, ImageChops.overlay(img, g), 0.10 if LIGHT else 0.16))
    return out

def background(t):
    global _bgs
    if _bgs is None: _bgs = _build_bg()
    base = _bgs[int(t * FPS / 2) % 3]
    ox = PAD + int(math.sin(t * 0.25) * PAD * 0.6)
    oy = PAD + int(math.cos(t * 0.2) * PAD * 0.6)
    return base.crop((ox, oy, ox + W, oy + H))

def tracked(d, xy, s, font, fill, spacing):
    x, y = xy
    for ch in s:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + spacing

def tracked_w(s, font, spacing):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    return sum(d.textlength(ch, font=font) for ch in s) + spacing * (len(s) - 1)

def chrome(img, t, total):
    d = ImageDraw.Draw(img)
    f = F(26, "SemiBold", False)
    tracked(d, (72, 98), "NEURAVON", f, WHITE, 9)
    hw = d.textlength("@neuravonlabs", font=F(26, "Medium", False))
    d.text((W - 72 - hw, 98), "@neuravonlabs", font=F(26, "Medium", False), fill=GREY)
    if TH["frame"]:
        d.rectangle((40, 40, W - 40, H - 40), outline=EM_D, width=2)
    d.line((72, H - 100, W - 72, H - 100), fill=mix(EM_D, 0.6), width=2)
    d.line((72, H - 100, 72 + (W - 144) * clamp(t / total), H - 100), fill=EM, width=2)

def overlay_rgba(img, fn, alpha):
    if alpha <= 0: return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    fn(ImageDraw.Draw(layer))
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    img.paste(layer, (0, 0), layer)

SHADOW = False   # overlay.py turns this on: soft dark shadow behind text over real footage
def text_c(img, y, s, font, color, alpha=1.0, dy=0):
    if alpha <= 0: return
    d = ImageDraw.Draw(img)
    w = d.textlength(s, font=font)
    if SHADOW:
        x0 = int((W - w) / 2); yy = int(y + dy)
        pad = 40; bw, bh = int(w) + pad * 2, int(font.size * 1.6) + pad * 2
        sh = Image.new("L", (bw, bh), 0)
        ImageDraw.Draw(sh).text((pad, pad + 4), s, font=font, fill=int(200 * clamp(alpha)))
        sh = sh.filter(ImageFilter.GaussianBlur(12))
        img.paste((0, 0, 0), (x0 - pad, yy - pad, x0 - pad + bw, yy - pad + bh), sh)
    overlay_rgba(img, lambda dd: dd.text(((W - w) / 2, y + dy), s, font=font, fill=color), alpha)

def anim_line(img, t, start, y, s, font, color=None, end=None):
    color = WHITE if color is None else color
    a = ein(t, start, 0.7)
    if end is not None: a *= eout(t, end)
    text_c(img, y, s, font, color, a, dy=int((1 - ein(t, start, 0.9)) * 55))

def label_c(img, t, start, y, s, color=None, end=None, size=28):
    """small letter-spaced uppercase label, centered"""
    color = EM if color is None else color
    a = ein(t, start, 0.7) * (eout(t, end) if end else 1)
    if a <= 0: return
    f = F(size, "SemiBold", False); s = s.upper()
    w = tracked_w(s, f, 8)
    overlay_rgba(img, lambda d: tracked(d, ((W - w) / 2, y), s, f, color, 8), a)

def rule_c(img, t, start, y, width=120, end=None):
    a = ein(t, start, 0.8) * (eout(t, end) if end else 1)
    if a <= 0: return
    w = width * a
    ImageDraw.Draw(img).line(((W - w) / 2, y, (W + w) / 2, y), fill=EM, width=2)

def wrap(s, font, maxw):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    lines, cur = [], ""
    for w_ in s.split():
        tst = (cur + " " + w_).strip()
        if d.textlength(tst, font=font) <= maxw: cur = tst
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def render(frame_fn, total, out):
    tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                          "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", tmp],
                         stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        p.stdin.write(frame_fn(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)
    else: raise SystemExit("ffmpeg failed")
