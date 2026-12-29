# Film 07 sound: light switch, door, server hum, a street in winter, the ticking of a pedestrian signal.
s=open('ep03_score.py').read();a=s.index("nt=lambda");exec(s[:a].replace('default_rng(33)','default_rng(77)').replace('D=37.4','D=37.9'))
b=s.index("# a small shop");exec(s[a:s.index("for c in(0,1):",a)])
exec(s[s.index("def piano"):b]);exec(s[s.index("def buzz"):s.index("for a in(.10,10.72")]);exec(s[s.index("def key("):s.index("def bell")])
exec(s[s.index("def knock"):s.index("put(fx,boom(34,2.4),2.18")])
IN=sum(seg(x,y,.03,.05) for x,y in((-1,5.75),(8.3,12.0),(33.2,34.75)));OUT=sum(seg(x,y,.05,.05) for x,y in((5.75,8.3),(12.0,33.2)))
for c in(0,1):      # an empty office: air and a quiet computer; outside: a city, wet road
    amb[:,c]+=(flt(r.normal(size=N),160)*.20+.020*np.sin(2*np.pi*100*t)+.010*np.sin(2*np.pi*200*t)+flt(r.normal(size=N),[300,1500],'band')*.016)*IN
    amb[:,c]+=(flt(r.normal(size=N),170)*.55*(1+.3*np.sin(t*.7+c))+flt(r.normal(size=N),[500,3800],'band')*.030*(1+.3*np.sin(t*1.1+c)))*OUT
def car(at,d=2.6,g=.10,l=1):q=T(d);x=flt(r.normal(size=len(q)),[250,2600],'band')*np.exp(-((q-d/2)/(d*.20))**2);p=np.linspace(-l,l,len(q));i=int(at*S);n=min(len(x),N-i);amb[i:i+n,0]+=(x*g*(1-p)*1.6)[:n];amb[i:i+n,1]+=(x*g*(1+p)*1.6)[:n]
car(5.9);car(14.2,3.,.07,-1);car(18.4,2.6,.09);car(25.0,3.,.06,-1);car(28.6,2.6,.06)
def switch(at,g=1.):
    for a_,g_ in((0,1.),(.045,.6)):q=T(.10);put(fx,flt(r.normal(size=len(q)),[600,4200],'band')*np.exp(-q*90)+.9*np.sin(2*np.pi*150*q)*np.exp(-q*60),at+a_,.75*g*g_,.3)
switch(.28,1.3);put(fx,boom(34,2.),.31,.45);ding(.95,(81,88),.075)
for a_,g_ in((1.35,.20),(1.72,.18),(2.05,.13),(2.35,.09)):knock(a_,g_)      # steps out
q=T(.85);put(fx,flt(r.normal(size=len(q)),[300,1400],'band')*np.sin(np.pi*q/.85)*(.6+.4*np.sin(2*np.pi*(9*q+6*q*q))),2.2,.10,.3)
q=T(.5);put(fx,np.sin(2*np.pi*(72*q+10*(1-np.exp(-q*30))))*np.exp(-q*11)+.4*flt(r.normal(size=len(q)),900)*np.exp(-q*26),3.18,.75,.2);knock(3.24,.35)
def ped(a0,a1,go):      # the signal: slow ticks on red, fast on green
    x=a0
    while x<a1:q=T(.05);put(fx,(np.sin(2*np.pi*(880 if go else 520)*q)+.4*np.sin(2*np.pi*(1760 if go else 1040)*q))*np.exp(-q*70),x,.10 if go else .075,.45);x+=.125 if go else .60
ped(5.95,8.25,0);ped(12.2,20.9,0);ped(20.95,25.2,1);ped(25.5,30.3,0);ped(30.45,33.15,1)
# the scan starts by itself
ding(8.35,(74,),.05);put(fx,riser(1.95),8.5,.26);put(fx,boom(31,3.2),10.46,1.);put(mus,braam(25),10.46,.34)
for i in(0,.17):q=T(.12);put(fx,flt(np.sign(np.sin(2*np.pi*560*q)),1700)*np.exp(-q*14),10.46+i,.07)
key(12.05,1.2);put(fx,boom(36,1.8),12.1,.30);q=T(.5);put(fx,flt(r.normal(size=len(q)),[500,5000],'band')*np.sin(np.pi*q/.5)**2,14.85,.10,-.1);put(fx,boom(34,2),15.8,.40)
for k in range(4):      # heartbeat on his face
    for o,g_ in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),17.5+k*.80+o,.44*g_)
put(fx,boom(38,1.6),20.95,.40);ding(20.95,(86,),.05)
key(24.76,2.);ding(24.82,(81,),.06);key(26.07,1.3)
for a_,m in((26.47,79),(26.67,83),(26.90,86)):ding(a_,(m,),.055)
q=T(.45);put(fx,flt(r.normal(size=len(q)),[700,6000],'band')*(q/.45)**1.5*np.exp(-q*3),27.2,.28,.2)
put(fx,riser(1.3),27.9,.24);put(fx,boom(37,3),29.24,.85)
for k,m in enumerate((74,78,81,86,90)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),29.26+k*.07,.065,-.4+.2*k)
for k in range(6):knock(31.9+k*.29,.17-.018*k)      # he crosses
put(fx,boom(36.7,4),34.75,.65)
# music: a warm D while he leaves, it sinks when the score drops, a pulse on the street, D again
for a,ms,d in((0,(38,50,57,62),3.4),(2.9,(43,50,59,62),3.4),(5.75,(38,50,57,66),3.0),(8.2,(37,49,52,57),2.6),(10.46,(34,46,53,58),3.0),(12.9,(38,50,53,57),3.2),(15.5,(36,48,51,57),2.7),(17.5,(34,46,53,57),3.7),(20.95,(43,50,55,59),2.9),(23.4,(40,52,55,59),3.),(25.9,(45,52,57,61),2.8),(27.7,(45,52,57,62),1.9),(29.24,(38,50,57,62,66),3.2),(31.8,(43,50,59,62,66),2.6),(33.7,(45,52,57,61,64),1.7),(34.75,(38,45,50,57,62,66,69),4.2)):
    w=a>29 or a<8;put(mus,pad(ms,d,1300 if w else 620),a,.21,-.25);put(mus,pad(ms,d,1150 if w else 540),a+.02,.21,.25)
def bass(a,m,g=.16):q=T(.24);put(mus,flt(np.sign(np.sin(2*np.pi*nt(m)*q)),420)*np.exp(-q*18),a,g,0)
a=12.2;k=0
while a<28.9:
    if not 20.6<a<20.95:bass(a,((38,38,45,38,41,38,45,43) if a<20.9 else (43,43,50,43,45,45,52,50))[k%8],.09+.004*(a-12))
    a+=.30;k+=1
for a,m,g in((.5,74,.4),(1.2,78,.35),(2.0,81,.35),(3.7,79,.35),(4.5,78,.35),(5.2,74,.35),(6.0,69,.35),(6.8,74,.35),(7.5,78,.3),(8.7,73,.4),(9.5,69,.4),(12.6,65,.45),(13.6,62,.4),(14.5,69,.35),(15.9,63,.45),(16.8,60,.4),(17.8,65,.45),(18.8,70,.4),(19.7,69,.4),(21.0,74,.5),(21.7,79,.4),(23.0,71,.35),(23.9,76,.4),(24.8,79,.45),(26.1,73,.4),(26.9,81,.4),(29.26,74,.6),(29.7,78,.5),(30.2,81,.5),(30.9,86,.5),(31.6,83,.45),(32.3,79,.45),(33.0,86,.4),(33.8,85,.4),(34.77,62,.6),(34.77,74,.5),(35.5,78,.45),(36.2,81,.45),(36.8,86,.3)):put(mus,piano(m),a,g*.36,(m-73)/22)
for i,a in enumerate([.40,3.60,5.95,8.55,12.25,15.2,17.75,20.97,22.45,23.85,26.25,27.95,29.35,30.85,33.4,34.92]):
    x,_=sf.read(f'g{i}.wav');x=flt(x,85,'high');x=x+.22*flt(x,240)+.18*flt(x,4600,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
exec(s[s.index("def verb"):s.index("env=")])
env=np.interp(t,[0,3,3.3,5.7,8.2,8.4,10.3,10.46,12,17.4,20.5,20.7,20.93,21,27.8,29.0,29.2,29.24,33,34.6,34.75,37.9],[.6,.7,.55,.8,.8,.45,.35,1.15,.8,.85,.85,.2,.2,1.,.85,.8,.3,1.15,1.,.8,1.2,1.])[:,None]
nb=np.interp(t,[0,20.5,20.7,20.92,20.97,37.9],[1,1,.45,.45,1,1])[:,None]
m=amb*.36*du*nb+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/.7,0,1)[:,None]*np.clip(t/.03,0,1)[:,None];sf.write('mix_ep07.wav',m/abs(m).max()*.94,S)
