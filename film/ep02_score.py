import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
S=48000;D=36.6;N=int(D*S);r=np.random.default_rng(21);t=np.arange(N)/S
def flt(x,f,k='low',o=2):return sosfilt(butter(o,f,k,fs=S,output='sos'),x)
def T(d):return np.arange(int(d*S))/S
def put(b,x,at,g=1.,pan=0.):
    i=int(at*S);x=x[:max(0,N-i)]
    b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2;b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
def seg(a,b,fi=.5,fo=.5):return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
nt=lambda m:440*2**((m-69)/12)
amb=np.zeros((N,2));mus=np.zeros((N,2));fx=np.zeros((N,2));vo=np.zeros((N,2))
for c in(0,1):
    amb[:,c]+=flt(r.normal(size=N),140)*.22*seg(-1,31.4,.1,.8)+flt(r.normal(size=N),[300,1200],'band')*.012*seg(-1,31.4,.1,.8)
def piano(m,d=3.2):
    q=T(d);f=nt(m);x=sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*q+r.random())*np.exp(-q*(.9+.75*h))/h**1.35 for h in range(1,9));return x*np.minimum(1,q/.004)+.05*flt(r.normal(size=len(q)),900)*np.exp(-q*60)
def pad(ms,d,br=900):
    q=T(d);x=np.zeros(len(q))
    for m in ms:
        for k in(-1,0,1):x+=2*((nt(m)*(1+k*.0035)*q+r.random())%1)-1
    x=flt(x/len(ms)/3,br,o=3);return x*np.minimum(1,q/1.4)*np.clip((d-q)/1.4,0,1)
def boom(f=34,d=2.4):q=T(d);return np.tanh(1.8*np.sin(2*np.pi*(f*q+9*(1-np.exp(-q*14))))*np.exp(-q*1.9))+.2*flt(r.normal(size=len(q)),500)*np.exp(-q*6)
def riser(d):q=T(d);p=q/d;return flt(r.normal(size=len(q)),[400,5000],'band')*p**2.6+.25*np.sin(2*np.pi*(90*q+130*q*q/d))*p**2
def braam(m,d=2.6):
    q=T(d);x=sum(2*((nt(m+o)*(1+k*.004)*q+r.random())%1)-1 for o in(0,12,19) for k in(-1,1))/6;e=np.minimum(1,q/.05)*np.exp(-q*1.25);return np.tanh(2.6*flt(x,1400*1.0))*e

# cold: E minor over a ticking pulse; the ending turns to G major
for a,ms,d in((2.6,(40,52,55,59),5.6),(7.7,(36,48,55,59),3.8),(10.9,(33,45,52,60),2.6),(12.8,(40,47,52,55),4.8),(17.1,(36,48,52,59),3.),(19.5,(38,50,57,59),3.8),(22.9,(40,52,55,62),1.7),(24.75,(43,50,59,62,67),4.4),(28.6,(36,48,55,64,67),3.),(31.1,(43,50,55,59,66,69),5.5)):
    w=a>24;put(mus,pad(ms,d,1500 if w else 620),a,.21,-.25);put(mus,pad(ms,d,1300 if w else 540),a+.02,.21,.25)
for a,m,g in((3.4,71,.45),(4.3,67,.4),(5.3,66,.35),(8.0,64,.45),(8.7,67,.4),(9.4,71,.45),(10.1,72,.4),(13.0,59,.5),(15.2,64,.4),(17.3,71,.5),(18.4,72,.4),(19.8,69,.4),(20.8,66,.4),(21.8,69,.4),(24.8,74,.6),(25.2,79,.5),(25.6,83,.45),(26.5,79,.5),(27.4,83,.45),(28.2,86,.45),(29.0,76,.5),(29.9,79,.45),(30.6,84,.45),(31.5,67,.6),(31.5,79,.5),(32.8,83,.45),(34.1,86,.4)):put(mus,piano(m),a,g*.36,(m-73)/22)
for k in range(64):            # muted pulse, tighter as the graph climbs; stops dead before "clean"
    a=5.2+k*.31
    if a<24.1:q=T(.22);m=(40,40,47,40)[k%4];put(mus,flt(np.sign(np.sin(2*np.pi*nt(m)*q)),420)*np.exp(-q*22),a,.17+.003*k,(-.3,.3)[k%2])
def buzz(at,d=.42,g=.3):
    q=T(d);x=np.tanh(3*np.sin(2*np.pi*158*q))*.6+.4*np.sin(2*np.pi*316*q);x=flt(x,[90,1400],'band')*np.minimum(1,q/.015)*np.minimum(1,(d-q)/.03);put(fx,x,at,g,.15);put(fx,flt(r.normal(size=len(q)),[700,2500],'band')*(np.sin(2*np.pi*79*q)>0)*.25,at,g,.15)
def ding(at,ms=(88,93),g=.07):
    for k,m in enumerate(ms):q=T(.8);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*7),at+k*.09,g,.1)
for a in(.12,.72,1.32,1.95):buzz(a,.36,.32);ding(a+.02,(83,),.045)
buzz(3.05,.3,.10);buzz(3.75,.3,.10);buzz(4.5,.3,.10)
for a in(5.5,6.35):buzz(a,.36,.32);ding(a+.02,(83,),.045)
put(fx,boom(33,3),2.98,.35);put(fx,boom(31,3),6.37,.55)
def rub(at,d,g,lo=300,hi=2600):q=T(d);put(fx,flt(r.normal(size=len(q)),[lo,hi],'band')*np.sin(np.pi*q/d)**2*(.6+.4*np.sin(q*19)),at,g)
rub(3.15,.7,.09);rub(29.6,1.2,.07);rub(28.95,.9,.035,200,900);rub(30.4,.7,.03,200,900)      # sheets, slow breath
put(fx,riser(2.6),7.95,.16)
for k in range(26):q=T(.03);put(fx,np.sin(2*np.pi*(700+34*k)*q)*np.exp(-q*120),7.95+k*.062*(1.1-.012*k),.05,-.1)       # counter ticking up
def key(at,g=1):
    q=T(.05);x=flt(r.normal(size=len(q)),[1200,5200],'band')*np.exp(-q*160)+.6*np.sin(2*np.pi*190*q)*np.exp(-q*110);put(fx,x,at,.2*g,r.uniform(-.25,.25));put(fx,x*.35,at+.06,.16*g)
for a in(10.55,10.66,10.8,10.9,11.02):key(a,.9)
put(fx,riser(1.6),11.3,.24);put(fx,boom(31,3),12.92,.9);put(mus,braam(28),12.92,.36)
q=T(.7);put(fx,flt(r.normal(size=len(q)),[500,3000],'band')*np.sin(np.pi*q/.7)**2,13.85,.10)
key(21.4,1.5);ding(21.45,(81,),.05)
a=21.75
while a<22.95:key(a,1.0);a+=r.choice([.08,.1,.13,.18])
key(23.35,1.4);put(fx,riser(1.0),23.3,.16)
put(fx,boom(37,3),24.72,.8)
for k,m in enumerate((79,83,86,91)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),24.74+k*.07,.06,-.4+.25*k)
for i in range(18):
    a=26.0+r.random()*5;q=T(.09+.06*r.random());f=r.uniform(3000,4600)
    for j in range(r.integers(2,5)):put(fx,np.sin(2*np.pi*(f*q+r.uniform(-1,1)*5000*q*q))*np.sin(np.pi*q/q[-1])**2,a+j*.13,.018,r.uniform(-.8,.8))
put(fx,riser(.9),30.3,.10);put(fx,boom(36.7,4),31.12,.75)
for i,a in enumerate([.35,3.4,5.4,8.75,11.25,14.05,17.85,19.85,23.25,24.98,26.45,29.7,31.5]):
    x,_=sf.read(f'b{i}.wav');x=flt(x,70,'high');x=x+.35*flt(x,220)+.18*flt(x,4200,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
# a hall for music, a small room for the voice
def verb(b,d,wet,hp=250):
    q=T(d);o=np.zeros_like(b)
    for c in(0,1):ir=flt(flt(r.normal(size=len(q)),5200),hp,'high')*np.exp(-q*6.2/d);ir/=np.sqrt((ir**2).sum());o[:,c]=fftconvolve(b[:,c],ir)[:N]
    return b+wet*o
mus=verb(mus,3.2,.42);fx=verb(fx,2.2,.22,150);vo=verb(vo,.7,.07)
e=np.convolve(np.abs(vo).sum(1),np.ones(9600)/9600,'same');du=(1-.45*np.clip(e/.06,0,1))[:,None]
env=np.interp(t,[0,3,7.9,10.9,12.8,13,17,22.9,24.1,24.2,24.68,24.75,28,31,31.2,36.6],[.45,.6,.75,.95,.8,1.1,.7,.75,.8,.12,.12,1.15,.95,.9,1.2,1.0])[:,None];m=amb*.26*du+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/1.1,0,1)[:,None]*np.clip(t/.3,0,1)[:,None];sf.write('mix_ep02.wav',m/abs(m).max()*.94,S)
