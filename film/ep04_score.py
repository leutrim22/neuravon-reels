import re
s=open('ep03_score.py').read();a=s.index("nt=lambda");exec(s[:a].replace('default_rng(33)','default_rng(44)'))
b=s.index("# a small shop");exec(s[a:s.index("for c in(0,1):",a)])
exec(s[s.index("def piano"):b]);exec(s[s.index("def ding"):s.index("for a in(.10,10.72")]);exec(s[s.index("def key("):s.index("def bell")])
exec(s[s.index("def knock"):s.index("put(fx,boom(34,2.4),2.18")])
BUS=lambda:np.maximum(seg(-1,19.25,.05,.12),seg(28.0,32.75,.12,.5))
# inside a night bus: engine, floor rattle, rain on the roof
e_=np.zeros(N)
for h,g_ in((1,.5),(2,.34),(3,.2),(4.5,.12)):e_+=g_*np.sin(2*np.pi*(38*h*t+.6*h*np.sin(2*np.pi*.11*t)))
e_=flt(e_*(1+.25*np.sin(2*np.pi*9.5*t)),190)+flt(r.normal(size=N),120)*1.1
for c in(0,1):amb[:,c]+=e_*.34*BUS()+flt(r.normal(size=N),[900,7500],'band')*(1+.3*np.sin(t*.8+c))*.055*BUS()+flt(r.normal(size=N),[250,900],'band')*.012*seg(19.25,28.,.2,.2)
def drop(at,g):q=T(.05);put(fx,flt(r.normal(size=len(q)),[1500,6000],'band')*np.exp(-q*150),at,g,r.uniform(-.8,.8))
for a in np.r_[r.uniform(0,19.2,150),r.uniform(28,32.6,38)]:drop(a,r.uniform(.03,.09))
# music: D minor, a slow pulse; it stops when the file opens, warms when it is closed
for a,ms,d in((0,(38,50,57),3.6),(3.0,(38,50,57,64),3.8),(6.2,(41,53,57,60),2.6),(10.9,(37,49,52,56),3.8),(14.1,(46,53,58,62),3.6),(17.2,(43,50,58,62),2.6),(19.2,(41,53,57,60),3.),(21.9,(38,50,56,57),3.),(24.4,(43,50,58,62),2.9),(26.86,(41,53,57,60,64),2.6),(28.6,(38,50,57,64),2.8),(31.0,(46,53,58,62,65),2.4),(32.7,(41,48,53,57,60,64,67),4.7)):
    w=a>26 or 14<a<20;put(mus,pad(ms,d,1250 if w else 620),a,.21,-.25);put(mus,pad(ms,d,1100 if w else 540),a+.02,.21,.25)
def bass(a,m,g=.17):q=T(.26);put(mus,flt(np.sign(np.sin(2*np.pi*nt(m)*q)),400)*np.exp(-q*17),a,g,0)
def tick(a,g=.03):q=T(.05);put(mus,flt(r.normal(size=len(q)),6000,'high')*np.exp(-q*90),a,g,.3)
a=3.05;k=0
while a<31.0:
    if a<8.9 or 17.3<a<21.8 or 22<a<26.6 or 28.3<a<29.9:bass(a,(38,38,45,38,41,38,45,48)[k%8]+(0 if a<21 else 0));k%2 and tick(a+.0,.05)
    a+=.29;k+=1
for a,m,g in((3.6,69,.4),(4.5,74,.4),(5.4,77,.35),(6.35,72,.35),(11.2,61,.45),(12.4,68,.45),(13.4,64,.4),(14.4,70,.4),(15.3,74,.4),(15.8,77,.5),(16.4,82,.35),(17.5,74,.35),(18.2,79,.35),(19.3,72,.4),(20.1,77,.4),(22.0,57,.4),(23.2,62,.45),(24.6,70,.45),(25.3,74,.4),(26.0,79,.4),(26.9,77,.6),(27.2,81,.5),(27.5,84,.4),(31.05,70,.5),(31.4,77,.5),(31.8,82,.45),(32.75,65,.6),(32.75,77,.5),(33.6,84,.45),(34.4,81,.4),(35.3,89,.3)):put(mus,piano(m),a,g*.36,(m-73)/22)
def step(at,g=1.):      # one typed character lands like a footstep
    knock(at,.75*g);q=T(.5);put(fx,np.sin(2*np.pi*(46*q+7*(1-np.exp(-q*26))))*np.exp(-q*9),at,.55*g);key(at,1.5*g)
for j in range(5):step(.12+.34*j,.75+.09*j)
key(1.98,1.6)
def shut(at,g=.4):q=T(.14);put(fx,np.sin(2*np.pi*(190*q-240*q*q))*np.exp(-q*36)+.5*flt(r.normal(size=len(q)),[700,3000],'band')*np.exp(-q*70),at,g);put(fx,flt(r.normal(size=len(q)),[2000,6000],'band')*np.exp(-q*120),at+.05,g*.5)
shut(2.38,.5)
for k in range(3):
    a=6.3+k*.633
    for j in range(5):key(a+.02+j*.035,.8)
    shut(a+.30,.45)
for j in range(5):step(8.35+.11*j,.55+.06*j)
key(8.98,1.6);put(fx,boom(31,3.2),9.5,1.);put(mus,braam(25),9.5,.30)
for k in range(4):      # heartbeat on his face
    for o,g_ in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),10.9+k*.82+o,.42*g_)
q=T(1.1);put(fx,flt(r.normal(size=len(q)),[600,5000],'band')*np.sin(np.pi*q/1.1)**2*np.exp(-q*1.5),14.1,.22,.2)      # doors breathe at the stop
put(fx,boom(36,2),15.7,.3)
a=17.42
while a<18.8:key(a,.7);a+=r.choice([.07,.09,.12,.16])
q=T(.45);put(fx,flt(r.normal(size=len(q)),[700,6000],'band')*(q/.45)**1.5*np.exp(-q*3),18.95,.3,.2);ding(19.0,(81,88),.06)
ding(19.35,(84,91),.05);key(21.05,1.6);put(fx,riser(.9),21.05,.2);put(fx,boom(31,2.6),21.95,.75);put(fx,boom(37,1.5),23.22,.3)
key(25.2,1.5);ding(25.25,(81,),.05);key(26.62,1.4);put(fx,boom(37,3),26.9,.55)
for k,m in enumerate((77,81,84,89)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),26.92+k*.07,.06,-.4+.25*k)
for j in range(5):step(28.35+.24*j,.7+.07*j)
key(29.62,1.5);shut(30.1,.8);put(fx,boom(38,2),30.1,.35);put(fx,boom(36.7,4),32.75,.7)
for i,a in enumerate([.45,3.25,6.65,9.75,11.05,14.35,15.75,17.55,19.4,21.45,24.6,28.15,30.3,32.9]):
    x,_=sf.read(f'd{i}.wav');x=flt(x,85,'high');x=x+.22*flt(x,240)+.18*flt(x,4600,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
exec(s[s.index("def verb"):s.index("env=")])
env=np.interp(t,[0,3.,3.2,8.2,8.9,9.05,9.5,10.8,14.2,19,21,21.9,24.4,26.2,26.8,26.9,28,28.2,29.6,29.7,30.9,31.05,32.7,32.8,37.4],[.35,.5,.8,.8,.5,.0,1.,.75,.8,.85,.75,1.05,.8,.75,.35,1.,.9,.7,.6,.10,.15,1.,.95,1.2,1.])[:,None]
nb=np.interp(t,[0,8.9,9.05,9.45,9.55,29.6,29.7,30.05,30.15,37.4],[1,1,.45,.45,1,1,.5,.5,1,1])[:,None]
m=amb*.36*du*nb+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/1.1,0,1)[:,None]*np.clip(t/.05,0,1)[:,None];sf.write('mix_ep04.wav',m/abs(m).max()*.94,S)
