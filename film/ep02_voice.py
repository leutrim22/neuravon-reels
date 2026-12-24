import soundfile as sf,numpy as np
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
L=["I slept eight hours. My app didn't.","Ten friends have the link.","So who used it, four thousand times?","And it's still going.","So I scan it.","My secret key. Right there in the page.","It always was.","I move it to the server. And kill the old one.","Scan again.","Clean.","Next morning. Seven A M.","Nothing.","A secret in your app, isn't a secret."]
for i,t in enumerate(L):
    p=k.tokenizer.phonemize(t,'en-us');a,sr=k.create(p,voice='am_michael',speed=.97,is_phonemes=True);a=resample_poly(a,2*103,100);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f'b{i}.wav',a,48000);print(i,round(len(a)/48000,2),t)
