import soundfile as sf,numpy as np
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
L=["One polite question. That's all it took.","My shop's new assistant. I built her in a weekend.","She never sleeps. She never gets tired.","And she never says no.","She... never... says no.","So, I scan her.","She tells strangers, about strangers.","I paste the fix.","Now she sees one customer at a time.","Same question.","She said no.","I've never been prouder.","Teach your bot, to say no."]
import sys
v=sys.argv[1] if len(sys.argv)>1 else 'af_heart'
for i,t in enumerate(L):
    p=k.tokenizer.phonemize(t,'en-us');a,sr=k.create(p,voice=v,speed=.9 if i==4 else 1.0,is_phonemes=True);a=resample_poly(a,2*103,103);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f'c{i}.wav',a,48000);print(i,round(len(a)/48000,2),t,p)
