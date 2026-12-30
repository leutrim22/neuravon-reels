import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
L=["This line is empty.","Or so I thought.","I run a small guesthouse. An A.I. answers my mail.","I can't see that line. It can.","Three twelve at night. It answered.","Four rooms. Four codes. Everyone asleep.","Nobody hacked it. Somebody asked.","I change every code. By hand.","Then I try the same trick.","It obeys anyone who writes.","One fix. It reads. I send.","Same email. Same empty line.","Nothing sent.","Your A.I. reads","what you can't see."]
v=sys.argv[1] if len(sys.argv)>1 else 'bm_george'
for i,t in enumerate(L):
    p=k.tokenizer.phonemize(t,'en-gb' if v[0]=='b' else 'en-us');a,sr=k.create(p,voice=v,speed=1.0,is_phonemes=True);a=resample_poly(a,2*103,103);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f'j{i}.wav',a,48000);print(i,round(len(a)/48000,2),t)
