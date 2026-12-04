import math, random, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
BG = (5, 8, 7)
EM = (16, 214, 140)       # emerald accent
EM_D = (8, 90, 60)
WHITE = (242, 245, 243)
GREY = (140, 150, 146)
FD = "/usr/share/fonts/opentype/inter/"

_fc = {}
def F(size, w="Bold", disp=True):
    k = (size, w, disp)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FD + ("InterDisplay-" if disp else "Inter-") + w + ".otf", size)
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x):
    x = clamp(x); return 1 - (1 - x) ** 3
def ein(t, start, dur=0.5): return ease((t - start) / dur)
def eout(t, end, dur=0.35): return 1 - ease((t - (end - dur)) / dur)

random.seed(7)
PARTS = [(random.random() * W, random.random() * H, random.uniform(0.3, 1.2), random.uniform(1, 3)) for _ in range(70)]

_glow = None
def background(t):
    global _glow
    if _glow is None:
        g = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(g)
        d.ellipse((W * 0.5 - 700, H * 0.42 - 700, W * 0.5 + 700, H * 0.42 + 700), fill=(10, 60, 42))
        _glow = g.filter(ImageFilter.GaussianBlur(260))
    img = _glow.copy()
    d = ImageDraw.Draw(img)
    # moving grid
    off = (t * 40) % 120
    for y in range(-120, H + 120, 120):
        yy = int(y + off)
        d.line((0, yy, W, yy), fill=(14, 28, 22), width=1)
    for x in range(0, W + 1, 120):
        d.line((x, 0, x, H), fill=(14, 28, 22), width=1)
    # particles
    for (x, y, sp, r) in PARTS:
        yy = (y - t * 60 * sp) % H
        a = 0.4 + 0.6 * (0.5 + 0.5 * math.sin(t * 2 + x))
        c = tuple(int(BG[i] + (EM[i] - BG[i]) * a * 0.55) for i in range(3))
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=c)
    return img

def chrome(img, t, total):
    d = ImageDraw.Draw(img)
    d.text((70, 90), "NEURAVON", font=F(38, "Black"), fill=WHITE)
    d.ellipse((290, 104, 302, 116), fill=EM)
    hw = d.textlength("@neuravonlabs", font=F(30, "Medium", False))
    d.text((W - 70 - hw, 96), "@neuravonlabs", font=F(30, "Medium", False), fill=GREY)
    # progress bar
    d.rectangle((70, H - 90, W - 70, H - 86), fill=(25, 40, 33))
    d.rectangle((70, H - 90, 70 + (W - 140) * clamp(t / total), H - 86), fill=EM)

def mix(c, a, base=BG):
    return tuple(int(base[i] + (c[i] - base[i]) * clamp(a)) for i in range(3))

def text_c(img, y, s, font, color, alpha=1.0, dy=0):
    """centered text with fade/slide; draws on a layer for true alpha"""
    if alpha <= 0: return
    d = ImageDraw.Draw(img)
    w = d.textlength(s, font=font)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).text(((W - w) / 2, y + dy), s, font=font, fill=color + (int(255 * clamp(alpha)),))
    img.paste(layer, (0, 0), layer)

def anim_line(img, t, start, y, s, font, color=WHITE, end=None):
    a = ein(t, start, 0.45)
    if end is not None: a *= eout(t, end)
    text_c(img, y, s, font, color, a, dy=int((1 - ein(t, start, 0.45)) * 40))

def wrap(s, font, maxw):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        tst = (cur + " " + w_).strip()
        if d.textlength(tst, font=font) <= maxw: cur = tst
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def overlay_rgba(img, fn, alpha):
    """fn(draw) draws onto RGBA layer; composited with alpha"""
    if alpha <= 0: return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    fn(ImageDraw.Draw(layer))
    if alpha < 1:
        a = layer.getchannel("A").point(lambda v: int(v * alpha))
        layer.putalpha(a)
    img.paste(layer, (0, 0), layer)

def render(frame_fn, total, out):
    tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                          "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", tmp],
                         stdin=subprocess.PIPE)
    n = int(total * FPS)
    for i in range(n):
        p.stdin.write(frame_fn(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)
    else: raise SystemExit("ffmpeg failed")
