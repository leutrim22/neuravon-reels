import soundfile as sf,numpy as np
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
L=["Two forty-seven A M. A stranger texts me.","Why can I see everyone's emails, in your app?","I launched it yesterday.","The A I wrote the code. It worked. So I shipped it.","Nobody checked it. Not even me.","So I scan it.","Four, out of a hundred.","My whole user table. Open to anyone.","One prompt. One fix.","Scan it again.","One hundred.","At sunrise, I text him back. Try now.","Someone will check your app.","Make sure it's you first."]
for i,t in enumerate(L):
    p=k.tokenizer.phonemize(t,'en-us');a,sr=k.create(p,voice='am_michael',speed=1.0,is_phonemes=True);a=resample_poly(a,2*103,100);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f'm{i}.wav',a,48000);print(i,round(len(a)/48000,2),t)
