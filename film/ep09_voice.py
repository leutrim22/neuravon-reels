import soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/reel/kf.onnx','/home/claude/reel/v.bin')
L=['Photo oh four twelve should be a bride.','This is a stranger\'s passport.','I\'m a wedding photographer. Couples send me everything, through my app.','The next one is a contract.','Then a baby. Nobody knows about it yet.','One folder, for every couple. It was faster.','If I can see all this, who else can?','I scan the app.','Eighty two. One problem.','Anyone can list the files. Anyone.','One fix. Every couple gets a private folder.','One hundred.','Lights off. Once more.','There she is.','Some pictures','are only for two people.']
v=sys.argv[1] if len(sys.argv)>1 else 'af_bella'
for i,t in enumerate(L):
    p=k.tokenizer.phonemize(t,'en-gb' if v[0]=='b' else 'en-us');a,sr=k.create(p,voice=v,speed=1.0,is_phonemes=True);a=resample_poly(a,2*103,103);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-900):n[-1]+3500];sf.write(f'k{i}.wav',a,48000);print(i,round(len(a)/48000,2),t)
