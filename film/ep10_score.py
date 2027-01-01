# Film 10 sound: a big stone hall at night, a cheerful little voice from seven stands, footsteps, a torch switch, piano.
s=open('ep03_score.py').read();a=s.index("nt=lambda");exec(s[:a].replace('default_rng(33)','default_rng(110)').replace('D=37.4','D=37.95'))
b=s.index("# a small shop");exec(s[a:s.index("for c in(0,1):",a)])
exec(s[s.index("def piano"):b]);exec(s[s.index("def ding"):s.index("for a in(.10,10.72")]);exec(s[s.index("def key("):s.index("put(fx,boom(34,2.4),2.18")])
DAY=seg(30.6,35.55,.05,.1);gd=np.zeros((N,2))
for c in(0,1):      # air of a large room, a far ventilator; birds and a few visitors in the morning
    amb[:,c]+=flt(r.normal(size=N),110)*.34*seg(-1,35.5,.1,.5)+flt(r.normal(size=N),[200,700],'band')*.020*(1+.5*np.sin(t*.7+c))*seg(-1,35.5,.1,.5)+flt(r.normal(size=N),[400,1800],'band')*.035*DAY*(1+.4*np.sin(t*2.1+c*2))
rr=np.random.default_rng(6)
for i in range(13):
    a_=30.8+rr.random()*4.4;q=T(.09+.06*rr.random());f=rr.uniform(3000,4500)
    for j in range(rr.integers(2,5)):put(fx,np.sin(2*np.pi*(f*q+rr.uniform(-1,1)*5000*q*q))*np.sin(np.pi*q/q[-1])**2,a_+j*.13,.018,rr.uniform(-.8,.8))
def step(at,g=.2,pan=0):q=T(.16);put(fx,flt(r.normal(size=len(q)),[120,1500],'band')*np.exp(-q*48)+.9*np.sin(2*np.pi*(82*q-60*q*q))*np.exp(-q*36),at,g,pan);put(fx,flt(r.normal(size=len(q)),[900,3800],'band')*np.exp(-q*85),at+.075,g*.35,pan)
def wake(at,pan=0,g=1.):      # a screen starts: relay, hum, two soft notes
    q=T(.05);put(fx,flt(r.normal(size=len(q)),[900,6000],'band')*np.exp(-q*120)+.7*np.sin(2*np.pi*1400*q)*np.exp(-q*120),at,.26*g,pan);q=T(.7);put(fx,np.sin(2*np.pi*120*q)*np.exp(-q*5)+.3*np.sin(2*np.pi*240*q)*np.exp(-q*6),at,.10*g,pan)
    for k,m in enumerate((81,86)):q=T(.7);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*7)*np.minimum(1,q/.004),at+.03+k*.09,.085*g,pan)
def sleep_(at,pan=0):
    for k,m in enumerate((81,74)):q=T(.5);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*9),at+k*.08,.06,pan)
    q=T(.25);put(fx,np.sin(2*np.pi*(150*q-170*q*q))*np.exp(-q*14),at,.34,pan);step(at,.10,pan)
GV=[sf.read(f'w{i}.wav')[0] for i in range(4)]
def guide(i,at,g=1.,pan=0,sp=1.):      # the guide talks through a small loudspeaker
    x=GV[i]
    if sp!=1:x=np.interp(np.arange(0,len(x),sp),np.arange(len(x)),x)
    x=flt(x,[260,5200],'band');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(gd,np.tanh(2.2*x)/1.9,at,g,pan)
WAKE=(10.55,11.42,11.02,12.0,11.74,12.22,12.38);SLEEP=(30.05,29.72,29.90,29.36,29.54,29.02,29.18);PAN=(.15,-.7,.5,-.55,.45,-.35,.3)
wake(.08,.1,1.5);guide(0,.15,1.1,.1);put(fx,boom(33,3.),.08,.55);wake(2.96,.1,.5)
put(fx,boom(31,2.6),1.78,.42)
key(4.05,2.4)      # torch on
for k in range(5):step(4.3+k*.52,.17,(-1)**k*.2)
q=T(.5);put(fx,flt(r.normal(size=len(q)),[300,2500],'band')*np.sin(np.pi*q/.5)**2,5.35,.10,.2);put(fx,boom(34,2.4),5.62,.5)
guide(1,8.72,.22,-.7);guide(1,9.75,.26,.7)
for k in range(5):      # his heart
    for o_,g_ in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),6.9+k*.74+o_,.38*g_)
for k,(a_,p_) in enumerate(zip(WAKE,PAN)):wake(a_,p_,1.1);guide(1,a_+.06,(.95,.8,.85,.65,.7,.55,.55)[k],p_,(1,.97,1.04,.94,1.07,.98,1.02)[k])
put(fx,boom(30,3.4),12.36,.75);put(mus,braam(25),12.36,.28)
a_=12.95
while a_<16.95:q=T(.05);put(fx,np.sin(2*np.pi*nt(93)*q)*np.exp(-q*70)*.6+flt(r.normal(size=len(q)),[1500,5000],'band')*np.exp(-q*190),a_,.085,.1);a_+=1/8.2
put(fx,boom(32,2.6),14.0,.6)
for k in range(9):guide(1,17.0+k*.19,.20+.012*k,PAN[k%7],(1,1.06,.95,1.1,.92)[k%5])
q=T(.12);key(18.85,1.5);put(fx,riser(1.0),18.9,.22);put(fx,boom(33,2.6),19.92,.70)
q=T(.5);put(fx,flt(r.normal(size=len(q)),[500,5000],'band')*np.sin(np.pi*q/.5)**2,21.6,.10,-.1);put(fx,boom(31,2.4),22.35,.62);put(mus,braam(26),22.35,.16)
key(24.0,2.);ding(24.05,(81,),.06);key(24.15,1.3)
for a_,m in((24.85,79),(25.45,83),(26.05,86)):ding(a_,(m,),.055)
put(fx,riser(.5),26.66,.20);put(fx,boom(37,3),27.16,.85)
for k,m in enumerate((74,78,81,86,90)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),27.18+k*.07,.065,-.4+.2*k)
guide(2,28.38,.95,.1)
for a_,p_ in zip(SLEEP,PAN):sleep_(a_,p_)
put(fx,boom(33,2.6),30.05,.5)
a_=30.9
for k in range(25):
    if k!=3 and k!=7:key(a_,.45)
    a_+=.053
ding(32.62,(81,86),.09);bell(33.5,.022,(86,93,98));put(fx,boom(36.7,4),35.55,.6)
# a small waltz-like figure in B minor for the ghost, a pulse while he works, D major in the morning
for a,ms,d in((0,(35,47,54,59),4.2),(4.0,(43,50,55,59),3.1),(6.8,(40,47,55,59),3.9),(10.5,(42,49,54,58),2.3),(12.36,(35,47,50,54),3.),(15.3,(43,50,55,58),2.),(17.0,(42,49,54,58),2.1),(19.92,(43,50,55,59),2.7),(22.35,(40,47,52,55),2.1),(24.1,(45,52,57,61),3.1),(27.16,(38,50,57,62,66),2.),(28.9,(43,50,59,62),2.1),(30.6,(38,50,57,62,66),3.2),(33.3,(43,50,59,62,66),2.5),(35.55,(38,45,50,57,62,66,69),3.6)):
    w=a>27;put(mus,pad(ms,d,1300 if w else 620),a,.21,-.25);put(mus,pad(ms,d,1150 if w else 540),a+.02,.21,.25)
def bass(a,m,g=.16):q=T(.24);put(mus,flt(np.sign(np.sin(2*np.pi*nt(m)*q)),420)*np.exp(-q*18),a,g,0)
a=18.9;k=0
while a<26.7:bass(a,(35,35,42,35,38,35,42,40)[k%8],.10+.006*(a-18.9));a+=.29;k+=1
def cel(m,a,g,pan=0):q=T(1.8);put(mus,sum(np.sin(2*np.pi*nt(m)*h*q)*np.exp(-q*(2.4+h*1.3))/h**1.6 for h in(1,2,4)),a,g,pan)      # a music box for the guide
for a,m in((1.85,83),(2.2,78),(2.55,74),(3.0,82),(3.35,78),(3.7,73),(10.6,83),(10.95,78),(11.3,74),(11.65,82),(12.0,78)):cel(m,a,.085,.3)
for a,m,g in((4.05,71,.45),(4.7,74,.35),(5.62,78,.5),(6.2,74,.3),(6.95,71,.45),(7.7,67,.35),(8.8,64,.45),(9.6,67,.35),(12.4,59,.5),(13.1,66,.4),(14.0,70,.45),(15.45,67,.45),(16.2,62,.4),(17.05,66,.45),(17.9,70,.4),(19.94,74,.45),(20.8,71,.35),(22.37,67,.45),(23.2,64,.35),(24.3,73,.4),(25.2,76,.4),(26.1,81,.4),(27.18,74,.6),(27.6,78,.5),(28.1,81,.4),(29.1,79,.35),(30.7,78,.5),(31.25,81,.4),(31.8,86,.4),(32.65,90,.45),(33.5,83,.5),(34.1,86,.4),(34.8,79,.4),(35.57,62,.6),(35.57,74,.5),(36.1,78,.45),(36.55,81,.45),(37.1,86,.3)):put(mus,piano(m),a,g*.38,(m-73)/22)
for i,a in enumerate([1.75,4.25,6.95,8.85,13.0,15.45,17.05,18.85,20.0,21.8,24.25,27.25,30.85,33.5,34.95,36.52]):
    x,_=sf.read(f'q{i}.wav');x=flt(x,75,'high');x=x+.18*flt(x,220)+.20*flt(x,4200,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
exec(s[s.index("def verb"):s.index("env=")])
gd=verb(gd,2.6,.34,300)
env=np.interp(t,[0,1.7,1.78,4,6.7,10.4,12.3,12.36,15,18.7,19.9,22.35,26.6,27.0,27.16,28.4,30.5,30.6,33,35.4,35.55,37.95],[.5,.6,.9,.9,.9,.8,.6,1.1,.85,.9,1.,1.05,.85,.3,1.15,.8,.6,1.,.9,.85,1.2,1.])[:,None]
m=amb*.42*du+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5+gd*1.15
m=np.tanh(m*.8);m*=np.clip((D-t)/.7,0,1)[:,None]*np.clip(t/.02,0,1)[:,None];sf.write('mix_ep10.wav',m/abs(m).max()*.94,S)
