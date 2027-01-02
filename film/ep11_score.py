# Film 11 sound: an egg on wood, a crack, an oven humming at four in the morning, a small pizzicato tune.
s=open('ep03_score.py').read();a=s.index("nt=lambda");exec(s[:a].replace('default_rng(33)','default_rng(111)').replace('D=37.4','D=37.95'))
b=s.index("# a small shop");exec(s[a:s.index("for c in(0,1):",a)])
exec(s[s.index("def piano"):b]);exec(s[s.index("def buzz"):s.index("for a in(.10,10.72")]);exec(s[s.index("def pop"):s.index("for a in(2.15")]);exec(s[s.index("def key("):s.index("put(fx,boom(34,2.4),2.18")])
for c in(0,1):      # oven and fridge; the street at first light
    amb[:,c]+=flt(r.normal(size=N),120)*.30*seg(-1,35.4,.1,.5)+flt(r.normal(size=N),[250,900],'band')*.022*(1+.4*np.sin(t*.9+c))*seg(-1,35.4,.1,.5)+(.010*np.sin(2*np.pi*100*t)+.006*np.sin(2*np.pi*200*t))*seg(-1,29.7,.1,.5)
def rollsnd(at,d,v0,v1,g=.5,pan=0):      # wood under a small round weight
    q=T(d);v=v0+(v1-v0)*q/d;ph=np.cumsum(v)/S/(.0222*2*np.pi);x=flt(r.normal(size=len(q)),[140,900],'band')*(.55+.45*np.sin(2*np.pi*ph)**2)+.5*flt(r.normal(size=len(q)),[60,220],'band')*(.5+.5*np.sin(2*np.pi*ph+1));put(fx,x*(v/max(v0,v1))**1.1*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.012),at,g,pan)
def tick(at,g):q=T(.06);put(fx,np.sin(2*np.pi*(1500*q-4000*q*q))*np.exp(-q*120)+.6*np.sin(2*np.pi*310*q)*np.exp(-q*80),at,g,.1)
def crack(at,g=1.):      # shell, then something wet
    for k in range(7):q=T(.035);put(fx,flt(r.normal(size=len(q)),[1800,9000],'band')*np.exp(-q*210),at+[0,.006,.013,.022,.034,.05,.075][k],g*[1,.8,.7,.5,.4,.3,.2][k],r.uniform(-.3,.3))
    q=T(.25);put(fx,np.sin(2*np.pi*(150*q-200*q*q))*np.exp(-q*30),at,.75*g);put(fx,flt(r.normal(size=len(q)),[250,1400],'band')*np.exp(-q*22)*(.6+.4*np.sin(2*np.pi*26*q)),at+.018,.55*g)
rollsnd(0,.94,.26,.5,1.25);tick(.94,.20);crack(1.33,1.1)
q=T(.43);put(fx,flt(r.normal(size=len(q)),[500,2400],'band')*(q/.43)**2,.91,.05)
put(fx,boom(34,2.6),2.75,.55)
for k in range(5):      # cardboard trays settle
    q=T(.12);put(fx,flt(r.normal(size=len(q)),[300,2600],'band')*np.exp(-q*40),2.85+k*.37,.05,(-.6,.6)[k%2])
pop(7.46,.2);pop(8.96,.22);pop(10.01,.18);put(fx,boom(35,1.6),10.02,.22)
buzz(12.22,.30,.30);ding(12.25,(86,81),.06);pop(12.32,.2);pop(14.61,.24);put(fx,boom(31,3.),14.62,.72);put(mus,braam(26),14.62,.20)
# the shop: steps outside, they stop, and then they are gone
def step(at,g=.2,pan=0):q=T(.16);put(fx,flt(r.normal(size=len(q)),[120,1500],'band')*np.exp(-q*48)+.9*np.sin(2*np.pi*(82*q-60*q*q))*np.exp(-q*36),at,g,pan);put(fx,flt(r.normal(size=len(q)),[900,3800],'band')*np.exp(-q*85),at+.075,g*.35,pan)
for k in range(5):step(18.42+k*.33,.30*.78**k,.1+.15*k)
put(fx,boom(33,2.2),18.5,.42)
for k in range(2):
    for o_,g_ in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),19.95+k*.62+o_,.40*g_)
key(21.1,1.5);put(fx,riser(.8),21.1,.22);put(fx,boom(33,2.6),21.94,.72)
q=T(.55);put(fx,flt(r.normal(size=len(q)),[500,5000],'band')*np.sin(np.pi*q/.55)**2,23.52,.10,-.1);put(fx,boom(31,2.4),24.3,.55);put(mus,braam(26),24.3,.15)
key(25.95,2.);ding(26.0,(81,),.06)
for a_,m in((26.77,79),(27.22,83),(27.72,86)):ding(a_,(m,),.055)
put(fx,riser(.5),28.2,.20);put(fx,boom(37,3),28.7,.80)
for k,m in enumerate((77,81,84,89,93)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),28.72+k*.07,.062,-.4+.2*k)
buzz(29.92,.28,.26);ding(29.96,(84,88),.055);key(31.78,2.2);pop(32.0,.2)
rollsnd(33.1,.60,.34,.34,1.25);tick(33.70,.16);q=T(.1);put(fx,flt(r.normal(size=len(q)),[200,900],'band')*np.exp(-q*60),33.70,.35)
bell(34.75,.020,(84,89,93));put(fx,boom(36.7,4),35.65,.6)
# music: F major while the joke lasts, D minor when it stops being one
for a,ms,d in((2.75,(41,53,57,60),3.2),(5.5,(46,53,58,62),2.5),(7.4,(38,50,53,57),3.1),(10.1,(36,48,52,58),2.5),(12.3,(34,46,50,53),2.7),(14.62,(38,50,53,56),3.0),(17.2,(38,50,53,57),3.1),(19.95,(36,43,48,52),2.1),(21.94,(34,46,50,53),2.6),(24.3,(33,45,49,55),2.2),(26.2,(36,48,52,58),2.6),(28.7,(41,53,57,60,65),2.1),(30.3,(46,53,58,62),3.0),(34.75,(41,48,53,57,60),1.5),(35.65,(41,48,53,57,60,65,69),3.4)):
    w=a<7 or a>28;put(mus,pad(ms,d,1300 if w else 600),a,.18,-.25);put(mus,pad(ms,d,1150 if w else 540),a+.02,.18,.25)
def pizz(m,a,g,pan=0):q=T(.5);f=nt(m);put(mus,sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(9+5*h))/h**1.2 for h in range(1,7))*np.minimum(1,q/.002)+.15*flt(r.normal(size=len(q)),1800)*np.exp(-q*150),a,g,pan)
def tune(a0,a1,pat,st,g):
    a=a0;k=0
    while a<a1:
        m=pat[k%len(pat)]
        if m:pizz(m,a,g*(1. if k%4==0 else .72),(-.35,.35)[k%2])
        a+=st;k+=1
tune(2.78,7.3,(53,65,60,65,58,65,62,67,53,69,60,65,55,64,60,0),.235,.34)
tune(7.45,12.1,(50,0,57,62,48,0,57,60),.29,.28);tune(12.4,14.5,(46,53,58,53,46,53,57,53),.27,.26)
tune(21.95,24.2,(46,46,53,46),.29,.26);tune(24.4,28.2,(45,52,57,52,48,55,60,64),.27,.28)
tune(28.75,33.0,(53,65,60,69,58,65,62,70,53,69,60,72,55,67,64,60),.235,.34);tune(34.78,37.0,(53,65,69,72,77,0,0,0),.22,.34)
for a,m,g in((2.78,77,.45),(4.4,74,.35),(5.75,70,.4),(7.5,69,.35),(10.1,67,.4),(12.35,65,.4),(14.64,62,.55),(15.8,68,.4),(17.25,69,.5),(18.5,57,.5),(19.3,65,.4),(21.96,70,.45),(24.32,61,.5),(26.3,76,.35),(28.72,77,.55),(29.2,81,.45),(30.0,82,.35),(31.8,79,.35),(34.77,81,.5),(35.67,65,.6),(35.67,77,.5),(36.2,81,.4),(36.7,84,.4),(37.1,89,.3)):put(mus,piano(m),a,g*.34,(m-73)/22)
for i,a in enumerate([.12,2.95,4.45,7.5,10.85,12.5,14.75,18.65,20.05,22.05,24.05,26.35,28.7,29.85,31.85,34.85,36.05]):
    x,_=sf.read(f'q{i}.wav');x=flt(x,85,'high');x=x+.20*flt(x,240)+.18*flt(x,4400,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
exec(s[s.index("def verb"):s.index("env=")])
env=np.interp(t,[0,2.7,2.75,7.3,12.2,14.5,14.65,17.2,18.45,18.5,19.9,21.9,26,28.2,28.6,28.7,33.0,33.1,34.7,34.76,37.95],[.3,.3,1.,.9,.8,.7,1.05,.9,.7,1.,.6,1.,.9,.7,.3,1.1,.9,.05,.05,1.1,1.1])[:,None]
m=amb*.40*du+mus*.55*du*env+fx*.64*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/.7,0,1)[:,None]*np.clip(t/.01,0,1)[:,None];sf.write('mix_ep11.wav',m/abs(m).max()*.94,S)
