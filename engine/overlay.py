"""Put NEURAVON typography + end card on top of real footage (e.g. a Canva AI video).

Usage from a script:
    import os; os.environ["NEURAVON_THEME"] = "noir_gold"
    from overlay import compose
    compose("footage.mp4", CUES, "Shkruaj «AI» në DM", "neuravon_<date>_<HHMM>")
CUES = [(start, end, [(text, size, weight, color_token), ...]), ...]  shown in the top third.
color_token: "fg" | "accent" | "muted".  Adds a 3 s end card. Keeps the footage's own audio.
"""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFilter
from common import *
import lib
lib.SHADOW = True

def _scrim():
    s = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(s)
    for y in range(0, 1000):
        d.line((0, y, W, y), fill=int(225 * (1 - y / 1000) ** 1.4))
    for y in range(H - 500, H):
        d.line((0, y, W, y), fill=int(150 * ((y - (H - 500)) / 500) ** 2))
    return s
SCRIM = None

def _frames(src):
    vf = f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield Image.frombytes("RGB", (W, H), b)

def _dur(src):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
                                          "-show_entries", "stream=duration", "-of", "csv=p=0", src]).decode().strip())

COL = {"fg": WHITE, "accent": EM, "muted": GREY}
def _cue(img, t, cue):
    st, en, lines = cue
    if t < st - 0.05 or t > en + 0.05: return
    y = 330
    for i, (s, size, wt, c) in enumerate(lines):
        f = F(size, wt)
        col = COL[c] if c in COL else c
        anim_line(img, t, st + i * 0.25, y, s, f, col, end=en)
        y += int(size * 1.25)

def compose(src, cues, button, name, end_len=3.0):
    global SCRIM
    SCRIM = SCRIM or _scrim()
    black = Image.new("RGB", (W, H), (0, 0, 0))
    out = f"../videos/{name}.mp4"; tmp = out + ".tmp.mp4"
    D = _dur(src); total = D + end_len
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-i", src,
                            "-filter_complex", f"[1:a]apad,atrim=0:{total:.3f},afade=t=out:st={total-2.0:.3f}:d=2[a]",
                            "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp],
                           stdin=subprocess.PIPE)
    preview = sys.argv[1:] if len(sys.argv) > 1 else []
    last = None; i = 0
    for fr in _frames(src):
        t = i / FPS
        img = Image.composite(black, fr, SCRIM)
        for c in cues: _cue(img, t, c)
        chrome(img, t, total)
        enc.stdin.write(img.tobytes())
        for p in preview:
            if abs(float(p) - t) < 0.5 / FPS: img.save(f"./out/prev_{name}_{p}.jpg", quality=85)
        last = fr; i += 1
    bg = Image.blend(last.filter(ImageFilter.GaussianBlur(28)), Image.new("RGB", (W, H), BG), 0.55)
    n_end = int(end_len * FPS)
    for k in range(n_end):
        t = D + k / FPS
        img = Image.blend(last, bg, ease(k / (0.6 * FPS)))
        cta_end(img, t, D + 0.2, button)
        chrome(img, t, total)
        enc.stdin.write(img.tobytes())
        for p in preview:
            if abs(float(p) - t) < 0.5 / FPS: img.save(f"./out/prev_{name}_{p}.jpg", quality=85)
    enc.stdin.close()
    if enc.wait() == 0: os.replace(tmp, out)
    else: raise SystemExit("ffmpeg failed")
