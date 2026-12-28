import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
L=["My mother presses one button.","And every photo she has disappears.","She thought she was winning a trip.","What did I do?","Nothing, Mom. I did.","I built that photo app for her.","She saw this.","And this was hiding behind it. My app.","One tap. Straight through the glass.","I scan it. Ninety two.","Looks fine.","The missing eight? Her photos.","One line closes it.","Now my app can't be hidden.","And I kept a backup.","She presses it again.","Still no trip.","One line of code.","Whole different ending."]
v=sys.argv[1] if len(sys.argv)>1 else 'am_michael'
for i,t in enumerate(L):
    p=k.tokenizer.phonemize(t,'en-us');a,sr=k.create(p,voice='af_sarah' if i==3 else v,speed=.90 if i==3 else .97,is_phonemes=True);a=resample_poly(a,2*103,94 if i==3 else 102) if 0 else resample_poly(a,2*103,108 if i==3 else 103);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f'f{i}.wav',a,48000);print(i,round(len(a)/48000,2),t)
