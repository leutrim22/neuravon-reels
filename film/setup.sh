#!/bin/bash
# Prepares a fresh machine for a film. Takes about 5 minutes. Run from the repo: bash film/setup.sh
set -e
K="$(cd "$(dirname "$0")" && pwd)"; mkdir -p /home/claude/movie /home/claude/dash /home/claude/ext /home/claude/reel ~/.fonts
cp "$K"/*.py "$K"/cloth_*.npz /home/claude/movie/; cp "$K"/ui/*.png /home/claude/dash/; cp "$K"/ui/[bcdehijkpq]_*.png /home/claude/movie/; cp "$K"/plates/* /home/claude/movie/ 2>/dev/null || true
cd /home/claude/movie
for s in run bad ok; do n=$([ $s = run ] && echo 0 || ([ $s = bad ] && echo 1 || echo 2)); cp "$K/ui/scan_${s}_mon.png" /home/claude/movie/scr$n.png; done
pip install -q --break-system-packages bpy scikit-image opencv-python-headless OpenEXR kokoro-onnx soundfile scipy brotli fonttools 2>&1 | grep -iE '^error' || true
[ -d /home/claude/ext/mh ] || git clone -q --depth 1 https://github.com/makehumancommunity/makehuman /home/claude/ext/mh
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f /home/claude/reel/kf.onnx ] || curl -sSL -o /home/claude/reel/kf.onnx $B/kokoro-v1.0.onnx
[ -f /home/claude/reel/v.bin ] || curl -sSL -o /home/claude/reel/v.bin $B/voices-v1.0.bin
cd /tmp && rm -rf gf && mkdir gf && cd gf && npm pack @fontsource-variable/geist @fontsource-variable/geist-mono >/dev/null 2>&1
for f in *.tgz; do mkdir "d_$f"; tar xzf "$f" -C "d_$f"; done
python3 - <<'P'
import glob,os
from fontTools.ttLib import TTFont
for f in glob.glob('/tmp/gf/d_*/package/files/*-latin-wght-normal.woff2'):
    t=TTFont(f);t.flavor=None;t.save(os.path.expanduser('~/.fonts/'+os.path.basename(f)[:-6]+'.ttf'))
P
fc-cache -f; python3 - <<'P'
import cv2,glob,numpy as np,os
os.chdir('/home/claude/movie')
for f in glob.glob('[afgmnorsvwy]_*.jpg')+glob.glob('ph_*.jpg')+glob.glob("ye_*.jpg"):cv2.imwrite(f[:-4]+'.png',cv2.imread(f))
for f in glob.glob('zz_*.npz'):np.save(f[:-4]+'.npy',np.load(f)['z'].astype(np.float32))
for f in glob.glob('mm_*.npz')+glob.glob('ix_*.npz'):np.save(f[:-4]+'.npy',np.load(f)['m'])
P
python3 -c "import bpy;print('ready, Blender',bpy.app.version_string)"
