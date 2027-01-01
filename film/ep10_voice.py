import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
# the guard (q*.wav) and the guide on the wall (w*.wav)
L=["Two in the morning. Who is it talking to?","I'm the night guard. I built that guide.","It answers every question.","I never asked, how many.","One visitor. Nine hundred questions.","He isn't even in the building.","And I pay for every answer.","So I scan it.","Eighty four. Sounds fine.","No limit. It would talk all night.","One fix. Twenty a minute. Then it rests.","One hundred.","Nine A M. One real question.","That one's on me.","Be kind to visitors.","Count them anyway."]
G=["Good evening! How can I help?","Good evening!","Too many questions. Good night.","Good morning!"]
v=sys.argv[1] if len(sys.argv)>1 else 'am_onyx'
def say(t,v,sp,f):
    p=k.tokenizer.phonemize(t,'en-gb' if v[0]=='b' else 'en-us');a,sr=k.create(p,voice=v,speed=sp,is_phonemes=True);a=resample_poly(a,2,1);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f,a,48000);print(f,round(len(a)/48000,2),t)
for i,t in enumerate(L):say(t,v,.98,f'q{i}.wav')
for i,t in enumerate(G):say(t,'af_heart',1.02,f'w{i}.wav')
