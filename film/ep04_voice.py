import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
L=["I'm not a hacker. I'm just bored.","Same bus. Same game. Five extra characters.","Most doors are locked.","This one isn't.","Every password they have. Open, to a guy on a bus.","Then I look up.","My mom books with them.","So I write to them.","By morning, someone reads it.","They scan it. One file, wide open.","They close it. And change every key.","Next night. Same five characters.","Locked.","Hope for the kind stranger. Don't plan on one."]
v=sys.argv[1] if len(sys.argv)>1 else 'am_puck'
for i,t in enumerate(L):
    p=k.tokenizer.phonemize(t,'en-us');a,sr=k.create(p,voice=v,speed=.93,is_phonemes=True);a=resample_poly(a,2*103,102);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f'd{i}.wav',a,48000);print(i,round(len(a)/48000,2),t,p)
