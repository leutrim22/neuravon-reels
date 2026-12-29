import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
L=["Friday, five fifty nine. Ship it. Lights off.","Rule one. Never ship on a Friday.","Rule two. I always do.","Nobody is there to see this.","A hundred this morning. Now, forty seven.","Every invoice. Open to anyone.","If I don't look, it stays open till Monday.","The light turns green.","I don't move.","One prompt. One thumb.","Ship it again.","Come on.","One hundred.","Now I cross.","You can leave.","Something should stay."]
v=sys.argv[1] if len(sys.argv)>1 else 'am_michael'
for i,t in enumerate(L):
    p=k.tokenizer.phonemize(t,'en-us');a,sr=k.create(p,voice=v,speed=.97,is_phonemes=True);a=resample_poly(a,2*103,103);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f'g{i}.wav',a,48000);print(i,round(len(a)/48000,2),t)
