"""Render a NEURAVON Remotion reel with an original music pad.
Usage: python3 render.py reels/<date>_<HHMM>.json [--pad A|B|C] [--still 2,6,10,13]
Output: ../videos/neuravon_<date>_<HHMM>.mp4 (1080x1920, 30 fps, 15 s, with audio)."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from footage import pad

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')

def main():
    a = sys.argv[1:]; key = 'A'; stills = None
    if '--pad' in a: i = a.index('--pad'); key = a[i + 1]; del a[i:i + 2]
    if '--still' in a: i = a.index('--still'); stills = a[i + 1].split(','); del a[i:i + 2]
    props = os.path.abspath(a[0]); name = 'neuravon_' + os.path.splitext(os.path.basename(props))[0]
    os.chdir(HERE); os.makedirs('out', exist_ok=True)
    if stills:
        for s in stills:
            subprocess.run(['npx', 'remotion', 'still', 'src/index.ts', 'Reel', f'out/{name}_{s}s.png', f'--props={props}',
                            f'--frame={int(float(s) * 30)}', f'--browser-executable={CHROME}', '--log=error'], check=True)
        return
    silent = f'out/{name}_silent.mp4'
    subprocess.run(['npx', 'remotion', 'render', 'src/index.ts', 'Reel', silent, f'--props={props}', '--codec=h264', '--crf=18',
                    '--x264-preset=veryfast', f'--browser-executable={CHROME}', '--log=error'], check=True)
    aud = f'out/{name}.m4a'; pad(aud, 15.0, key)
    final = f'../videos/{name}.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', aud, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
                    '-af', 'afade=t=in:d=0.6,afade=t=out:st=13:d=2', '-shortest', '-movflags', '+faststart', final], check=True)
    print(final)

if __name__ == '__main__': main()
