"""Build ~15 s 9:16 footage from free Pixabay clips + a soft original music pad.

    python3 footage.py out.mp4 "<url>@<start>-<end>" "<url>@<start>-<end>" ... [--pad A|B|C]

Each clip is cut, scaled/cropped to 1080x1920, 30 fps, and joined with 0.5 s crossfades.
The music pad is generated with ffmpeg (original, royalty-free): slow chords, low-passed, faded.
Pixabay API (key is private – keep it in the task prompt, never in this repo):
    https://pixabay.com/api/videos/?key=KEY&q=city+night&per_page=50&safesearch=true
"""
import sys, subprocess, os, tempfile

W, H, FPS, XF = 1080, 1920, 30, 0.5
CHORDS = {  # frequencies of soft chords (Hz)
    "A": [[110, 220, 261.6, 329.6], [98, 196, 246.9, 293.7], [87.3, 174.6, 220, 261.6], [98, 196, 246.9, 329.6]],
    "B": [[73.4, 146.8, 220, 277.2], [82.4, 164.8, 246.9, 311.1], [61.7, 123.5, 185, 233.1], [73.4, 146.8, 220, 293.7]],
    "C": [[130.8, 261.6, 329.6, 392], [110, 220, 277.2, 329.6], [116.5, 233.1, 293.7, 349.2], [98, 196, 246.9, 293.7]],
}

def run(cmd): subprocess.run(cmd, check=True)

def pad(path, dur, key="A"):
    seq = CHORDS[key]; seg = dur / len(seq)
    terms = []
    for i, ch in enumerate(seq):
        win = f"between(t,{i*seg:.3f},{(i+1)*seg+0.8:.3f})*min(1,(t-{i*seg:.3f})/0.8)*min(1,({(i+1)*seg+0.8:.3f}-t)/0.8)"
        s = "+".join(f"sin(2*PI*{f}*t)*{0.9 if j==0 else 0.45}" for j, f in enumerate(ch))
        terms.append(f"({win})*({s})")
    expr = "0.06*(" + "+".join(terms) + ")*(0.85+0.15*sin(2*PI*0.25*t))"
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"aevalsrc='{expr}':s=44100:d={dur:.2f}",
         "-f", "lavfi", "-i", f"anoisesrc=c=pink:a=0.006:d={dur:.2f}",
         "-filter_complex", f"[0][1]amix=inputs=2:normalize=0,lowpass=f=1800,aecho=0.8:0.7:120:0.25,"
         f"afade=t=in:d=1.2,afade=t=out:st={dur-1.5:.2f}:d=1.5,pan=stereo|c0=c0|c1=c0",
         "-c:a", "aac", "-b:a", "192k", path])

def main():
    args = sys.argv[1:]; key = "A"
    if "--pad" in args:
        i = args.index("--pad"); key = args[i + 1]; del args[i:i + 2]
    out, clips = args[0], args[1:]
    tmp = tempfile.mkdtemp(); parts = []
    for k, c in enumerate(clips):
        url, rng = c.rsplit("@", 1); a, b = map(float, rng.split("-"))
        src = os.path.join(tmp, f"src{k}.mp4")
        run(["curl", "-sSL", "-o", src, url])
        p = os.path.join(tmp, f"p{k}.mp4")
        run(["ffmpeg", "-y", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", src, "-an",
             "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1,"
                    f"eq=contrast=1.05:saturation=0.92",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", p])
        parts.append((p, b - a))
    # crossfade chain
    inputs = sum([["-i", p] for p, _ in parts], [])
    fc, last, off = [], "[0:v]", 0.0
    for k in range(1, len(parts)):
        off += parts[k - 1][1] - XF
        fc.append(f"{last}[{k}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[v{k}]"); last = f"[v{k}]"
    total = sum(d for _, d in parts) - XF * (len(parts) - 1)
    vid = os.path.join(tmp, "v.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs
    if fc: cmd += ["-filter_complex", ";".join(fc), "-map", last]
    run(cmd + ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", vid])
    aud = os.path.join(tmp, "a.m4a"); pad(aud, total + 3.5, key)   # +3.5 s so the end card has music too
    run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", aud, "-map", "0:v", "-map", "1:a", "-c", "copy", out])
    print(out, round(total, 2), "s")

if __name__ == "__main__":
    main()


def splice(base, tech_url, tech_start, at, length, out):
    """Insert a technology clip into real footage (e.g. a Canva video) from `at` for `length` s,
    with 0.5 s crossfades, keeping the base footage's own audio (music) untouched.
    python3 -c "import footage; footage.splice('../footage/x.mp4', URL, 1.0, 7.5, 3.8, '../footage/y.mp4')" """
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, "t.mp4"); run(["curl", "-sSL", "-o", src, tech_url])
    vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1"
    a = os.path.join(tmp, "a.mp4"); b = os.path.join(tmp, "b.mp4"); c = os.path.join(tmp, "c.mp4")
    enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an"]
    run(["ffmpeg", "-y", "-v", "error", "-i", base, "-t", f"{at + XF/2:.3f}", "-vf", vf] + enc + [a])
    run(["ffmpeg", "-y", "-v", "error", "-ss", str(tech_start), "-t", f"{length + XF:.3f}", "-i", src,
         "-vf", vf + ",eq=saturation=0.95"] + enc + [b])
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{at + length - XF/2:.3f}", "-i", base, "-vf", vf] + enc + [c])
    da = at + XF / 2; db = length + XF
    v = os.path.join(tmp, "v.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-i", a, "-i", b, "-i", c, "-filter_complex",
         f"[0:v][1:v]xfade=transition=fade:duration={XF}:offset={da - XF:.3f}[x];"
         f"[x][2:v]xfade=transition=fade:duration={XF}:offset={da + db - 2*XF:.3f}[v]", "-map", "[v]"] + enc + [v])
    run(["ffmpeg", "-y", "-v", "error", "-i", v, "-i", base, "-map", "0:v", "-map", "1:a", "-c", "copy", "-shortest", out])
    print(out)
