import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
L=["Ten minutes to six. The client is calling.","My first big project. It's done.","I just have to press send.","But if something leaks,","it leaks with my name on it.","So I check it first.","Thirty nine.","Her customers. Their addresses. Open to anyone.","Three problems. Seven minutes.","One.","Two.","Three.","Come on.","Send.","She'll never know.","I will.","The best work is the problem they never see."]
v=sys.argv[1] if len(sys.argv)>1 else 'am_fenrir'
for i,t in enumerate(L):
    p=k.tokenizer.phonemize(t,'en-us');a,sr=k.create(p,voice=v,speed=.95,is_phonemes=True);a=resample_poly(a,2*103,102);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f'e{i}.wav',a,48000);print(i,round(len(a)/48000,2),t)
