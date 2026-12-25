import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
S=48000;D=37.4;N=int(D*S);r=np.random.default_rng(33);t=np.arange(N)/S
def flt(x,f,k='low',o=2):return sosfilt(butter(o,f,k,fs=S,output='sos'),x)
def T(d):return np.arange(int(d*S))/S
def put(b,x,at,g=1.,pan=0.):
    i=int(at*S);x=x[:max(0,N-i)]
    b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2;b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
def seg(a,b,fi=.5,fo=.5):return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
nt=lambda m:440*2**((m-69)/12)
amb=np.zeros((N,2));mus=np.zeros((N,2));fx=np.zeros((N,2));vo=np.zeros((N,2))
for c in(0,1):
    amb[:,c]+=flt(r.normal(size=N),140)*.22*seg(-1,32.8,.1,.8)+flt(r.normal(size=N),[300,1200],'band')*.012*seg(-1,32.8,.1,.8)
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

# a small shop: warm F major on piano; it loses its third when she gives the address away; quiet; then F again
for a,ms,d in((3.7,(41,53,57,60),3.7),(6.7,(46,53,58,62),4.4),(10.5,(38,50,56,57),3.6),(13.4,(37,49,52,56),3.9),(16.6,(34,46,53,58),2.2),(18.0,(38,50,53,57),4.),(21.3,(43,50,58,62),4.),(25.35,(41,53,57,60,64),3.),(28.55,(46,53,58,62,65),3.4),(30.7,(41,53,57,60,67),3.),(32.6,(41,48,53,57,60,64,67),4.8)):
    w=a>25 or a<10;put(mus,pad(ms,d,1300 if w else 560),a,.19 if a<10 else .21,-.25);put(mus,pad(ms,d,1150 if w else 500),a+.02,.19 if a<10 else .21,.25)
for k,m in enumerate((65,72,69,77,72,69,70,77,74,82,77,74,72,74)):a=4.05+k*.47;put(mus,piano(m+(0 if k%3 else 0)),a,(.20 if k%3 else .26),(m-73)/22)
for a,m,g in((10.75,62,.45),(12.05,68,.5),(13.7,61,.45),(14.6,68,.4),(15.6,64,.4),(18.5,57,.4),(19.9,62,.45),(20.8,65,.4),(21.7,70,.45),(22.5,74,.4),(23.4,77,.4),(24.2,74,.35),(25.42,77,.6),(25.8,81,.5),(26.2,84,.4),(28.62,70,.5),(29.0,77,.5),(29.4,82,.5),(30.0,86,.4),(30.9,65,.5),(31.3,72,.45),(31.7,77,.45),(32.1,81,.4),(32.7,65,.6),(32.7,77,.5),(33.6,84,.45),(34.7,81,.4),(35.4,89,.3)):put(mus,piano(m),a,g*.36,(m-73)/22)
for k in range(48):
    a=12.0+k*.29
    if a<24.6:q=T(.22);m=(38,38,45,38)[k%4];put(mus,flt(np.sign(np.sin(2*np.pi*nt(m)*q)),420)*np.exp(-q*22),a,.15+.003*k,(-.3,.3)[k%2])
rn=flt(r.normal(size=N),[1800,7000],'band')*(1+.25*np.sin(t*.9));amb+=np.stack([rn,np.roll(rn,911)],1)*(.020*seg(-1,33,.1,1))[:,None]      # wet street outside
def buzz(at,d=.42,g=.3):
    q=T(d);x=np.tanh(3*np.sin(2*np.pi*158*q))*.6+.4*np.sin(2*np.pi*316*q);x=flt(x,[90,1400],'band')*np.minimum(1,q/.015)*np.minimum(1,(d-q)/.03);put(fx,x,at,g,.15);put(fx,flt(r.normal(size=len(q)),[700,2500],'band')*(np.sin(2*np.pi*79*q)>0)*.25,at,g,.15)
def ding(at,ms=(88,93),g=.07):
    for k,m in enumerate(ms):q=T(.8);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*7),at+k*.09,g,.1)
for a in(.10,10.72,26.8):buzz(a,.30,.26);ding(a+.03,(88,93),.06)
def pop(at,g=.12):q=T(.09);put(fx,np.sin(2*np.pi*(420*q+1600*q*q))*np.exp(-q*42),at,g,-.1)
for a in(2.15,12.0,28.5):pop(a,.2)
for a,b_ in((1.35,2.1),(11.45,11.95),(27.75,28.0)):
    x=a
    while x<b_:pop(x,.035);x+=.13
def key(at,g=1):
    q=T(.05);x=flt(r.normal(size=len(q)),[1200,5200],'band')*np.exp(-q*160)+.6*np.sin(2*np.pi*190*q)*np.exp(-q*110);put(fx,x,at,.2*g,r.uniform(-.25,.25));put(fx,x*.35,at+.06,.16*g)
def bell(at,g,ms=(91,98,103)):
    for k,m in enumerate(ms):q=T(2.2);put(fx,np.sin(2*np.pi*nt(m)*q+.6*np.sin(2*np.pi*nt(m)*2.76*q)*np.exp(-q*9))*np.exp(-q*(3+k)),at+k*.013,g/(1+k*.6),.45)
def knock(at,g):q=T(.16);put(fx,np.sin(2*np.pi*(120*q-90*q*q))*np.exp(-q*34)+.3*flt(r.normal(size=len(q)),1400)*np.exp(-q*70),at,g,-.2)
put(fx,boom(34,2.4),2.18,.28);bell(4.0,.030)
for a in(5.3,6.15,7.9,9.0):knock(a,.16)                                  # boxes put on the counter
put(fx,boom(32,3),12.02,.65)
for k in range(5):                                                      # heartbeat on her face
    for o,g in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),13.5+k*.8+o,.42*g)
for a in(16.3,16.42,16.55,16.72,16.8,17.0):key(a,.9)
put(fx,riser(1.4),16.65,.22);put(fx,boom(31,3),18.1,.85);put(mus,braam(26),18.1,.34)
q=T(.7);put(fx,flt(r.normal(size=len(q)),[500,3000],'band')*np.sin(np.pi*q/.7)**2,19.05,.10);put(fx,boom(36,1.6),19.95,.3)
key(22.3,1.5);ding(22.35,(81,),.05)
a=22.7
while a<24.7:key(a,.8);a+=r.choice([.08,.1,.13,.18,.3])
key(24.95,1.4);put(fx,boom(37,3),25.4,.6)
for k,m in enumerate((77,81,84,89)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),25.42+k*.07,.06,-.4+.25*k)
for a,g in((30.68,1.),(30.73,.6)):q=T(.10);put(fx,flt(r.normal(size=len(q)),[600,4200],'band')*np.exp(-q*90)+.9*np.sin(2*np.pi*150*q)*np.exp(-q*60),a,.42*g,.3)      # light switch
for k in range(5):knock(31.0+k*.30,.10-.012*k)                          # steps to the door
bell(32.15,.045);put(fx,boom(36.7,4),32.62,.7)
for i,a in enumerate([.45,4.08,7.1,9.45,13.85,15.75,18.95,21.65,22.95,26.95,29.55,31.05,32.95]):
    x,_=sf.read(f'c{i}.wav');x=flt(x,85,'high');x=x+.22*flt(x,240)+.18*flt(x,4600,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
# a hall for music, a small room for the voice
def verb(b,d,wet,hp=250):
    q=T(d);o=np.zeros_like(b)
    for c in(0,1):ir=flt(flt(r.normal(size=len(q)),5200),hp,'high')*np.exp(-q*6.2/d);ir/=np.sqrt((ir**2).sum());o[:,c]=fftconvolve(b[:,c],ir)[:N]
    return b+wet*o
mus=verb(mus,3.2,.42);fx=verb(fx,2.2,.22,150);vo=verb(vo,.7,.07)
e=np.convolve(np.abs(vo).sum(1),np.ones(9600)/9600,'same');du=(1-.45*np.clip(e/.06,0,1))[:,None]
env=np.interp(t,[0,3.9,4.1,10.5,10.7,12.1,16.7,18.1,21,24.7,25.3,25.4,26.6,27.9,28.45,28.55,32.5,32.7,37.4],[.45,.5,.9,.9,.45,.8,.75,1.1,.75,.75,.35,1.0,.6,.10,.10,1.05,.95,1.2,1.0])[:,None];m=amb*.26*du+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/1.1,0,1)[:,None]*np.clip(t/.3,0,1)[:,None];sf.write('mix_ep03.wav',m/abs(m).max()*.94,S)
