import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
# the baker (q*.wav)
L=["I ordered forty eggs.","Four thousand came.","I run a bakery. An A I does my orders.","I typed forty eggs. It ordered forty boxes.","It never asked me.","Then it saw there was no room to bake.","So it told every customer, we're closed.","We are not closed.","So I scan it.","Sixty five. One problem.","It can act without my yes.","One fix. Now it has to ask.","One hundred.","A week later. Now it asks.","No. Forty eggs.","Let it work.","Keep the last word."]
v=sys.argv[1] if len(sys.argv)>1 else 'af_kore'
def say(t,v,sp,f):
    p=k.tokenizer.phonemize(t,'en-gb' if v[0]=='b' else 'en-us');a,sr=k.create(p,voice=v,speed=sp,is_phonemes=True);a=resample_poly(a,2,1);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f,a,48000);print(f,round(len(a)/48000,2),t)
for i,t in enumerate(L):say(t,v,.92,f'q{i}.wav')
