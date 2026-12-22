import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
S=48000;D=38.0;N=int(D*S);r=np.random.default_rng(8);t=np.arange(N)/S
def flt(x,f,k='low',o=2):return sosfilt(butter(o,f,k,fs=S,output='sos'),x)
def T(d):return np.arange(int(d*S))/S
def put(b,x,at,g=1.,pan=0.):
    i=int(at*S);x=x[:max(0,N-i)]
    b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2;b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
def seg(a,b,fi=.5,fo=.5):return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
nt=lambda m:440*2**((m-69)/12)
amb=np.zeros((N,2));mus=np.zeros((N,2));fx=np.zeros((N,2));vo=np.zeros((N,2))
for c in(0,1):
    amb[:,c]+=flt(r.normal(size=N),140)*.22*seg(-1,33,.1,1)+flt(r.normal(size=N),[300,1200],'band')*.012*seg(-1,33,.1,1)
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

for a,ms,d in((3.4,(38,50,57,62),6.),(9.0,(34,50,53,58),6.2),(14.9,(33,45,52,57),3.7),(18.3,(34,46,53,61),3.6),(21.5,(41,48,57,60),3.4),(24.3,(43,50,58,62),2.),(25.9,(38,50,57,62,66),3.4),(28.9,(43,50,59,62,66),3.8),(32.4,(38,50,57,62,66,69),5.6)):
    put(mus,pad(ms,d,600 if a<25 else 1500),a,.21,-.25);put(mus,pad(ms,d,520 if a<25 else 1300),a+.02,.21,.25)
for a,m,g in((3.8,74,.4),(5.2,73,.4),(6.9,69,.4),(9.1,70,.5),(10.2,65,.4),(11.4,62,.4),(12.9,65,.45),(14.0,64,.35),(18.5,61,.4),(19.9,58,.4),(21.7,72,.5),(22.4,69,.4),(23.2,65,.4),(26.0,74,.6),(26.4,78,.5),(26.9,81,.5),(27.6,78,.45),(28.4,74,.45),(29.1,79,.5),(29.8,83,.45),(30.6,86,.5),(31.4,83,.4),(32.7,74,.6),(32.7,62,.5),(32.8,78,.45),(34.6,81,.45),(35.9,86,.35)):put(mus,piano(m),a,g*.36,(m-73)/22)
def buzz(at,d=.42,g=.3):
    q=T(d);x=np.tanh(3*np.sin(2*np.pi*158*q))*.6+.4*np.sin(2*np.pi*316*q);x=flt(x,[90,1400],'band')*np.minimum(1,q/.015)*np.minimum(1,(d-q)/.03);put(fx,x,at,g,.15);put(fx,flt(r.normal(size=len(q)),[700,2500],'band')*(np.sin(2*np.pi*79*q)>0)*.25,at,g,.15)
def ding(at,ms=(88,93),g=.07):
    for k,m in enumerate(ms):q=T(.8);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*7),at+k*.09,g,.1)
buzz(.12);buzz(.66);ding(1.12);put(fx,boom(33,3),1.15,.4)
for i in range(22):                                            # heartbeat under the bad news
    a=3.9+i*.82
    if a<21.5:
        for o,g in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),a+o,.34*g*(.55+.022*i))
put(fx,riser(1.6),15.05,.24);put(fx,boom(31,3),16.62,.9);put(mus,braam(33),16.62,.36)
for i in(0,.17):q=T(.12);put(fx,flt(np.sign(np.sin(2*np.pi*560*q)),1700)*np.exp(-q*14),16.62+i,.09)
def key(at,g=1):
    q=T(.05);x=flt(r.normal(size=len(q)),[1200,5200],'band')*np.exp(-q*160)+.6*np.sin(2*np.pi*190*q)*np.exp(-q*110);put(fx,x,at,.2*g,r.uniform(-.25,.25));put(fx,x*.35,at+.06,.16*g)
a=9.3
while a<14.6:key(a,.4);a+=r.choice([.1,.13,.18,.5,.8],p=[.25,.25,.2,.2,.1])
a=21.62
while a<23.0:key(a,1.1);a+=r.choice([.08,.1,.13,.18])
key(23.55,1.5);ding(23.6,(81,),.05);key(25.0,1.4)
put(fx,riser(1.7),24.25,.3);put(fx,boom(37,3),25.95,.85)
for k,m in enumerate((74,78,81,86,90)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),25.97+k*.07,.065,-.4+.2*k)
for i in range(16):
    a=27.4+r.random()*5;q=T(.09+.06*r.random());f=r.uniform(3000,4600)
    for j in range(r.integers(2,5)):put(fx,np.sin(2*np.pi*(f*q+r.uniform(-1,1)*5000*q*q))*np.sin(np.pi*q/q[-1])**2,a+j*.13,.02,r.uniform(-.8,.8))
buzz(31.0,.3,.2);ding(31.35,(86,90),.06);put(fx,riser(1.2),31.2,.14);put(fx,boom(36.7,4),32.42,.85)
for i,a in enumerate([.3,3.85,7.2,9.2,12.85,15.2,16.95,18.65,21.85,24.6,26.05,27.5,32.95,34.75]):
    x,_=sf.read(f'm{i}.wav');x=flt(x,70,'high');x=x+.35*flt(x,220)+.18*flt(x,4200,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
# a hall for music, a small room for the voice
def verb(b,d,wet,hp=250):
    q=T(d);o=np.zeros_like(b)
    for c in(0,1):ir=flt(flt(r.normal(size=len(q)),5200),hp,'high')*np.exp(-q*6.2/d);ir/=np.sqrt((ir**2).sum());o[:,c]=fftconvolve(b[:,c],ir)[:N]
    return b+wet*o
mus=verb(mus,3.2,.42);fx=verb(fx,2.2,.22,150);vo=verb(vo,.7,.07)
e=np.convolve(np.abs(vo).sum(1),np.ones(9600)/9600,'same');du=(1-.45*np.clip(e/.06,0,1))[:,None]
env=np.interp(t,[0,3.7,9,15,16.5,16.7,18.4,24,25.9,26.0,28,32.3,32.5,38],[.5,.6,.65,.6,.85,1.15,.75,.7,.95,1.2,.9,1.0,1.3,1.1])[:,None];m=amb*.26*du+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/1.1,0,1)[:,None]*np.clip(t/.3,0,1)[:,None];sf.write('mix2.wav',m/abs(m).max()*.94,S)
