# Film 09 sound: water in a tray, a dripping line, a darkroom timer, one light switch, piano.
s=open('ep03_score.py').read();a=s.index("nt=lambda");exec(s[:a].replace('default_rng(33)','default_rng(99)').replace('D=37.4','D=37.95'))
b=s.index("# a small shop");exec(s[a:s.index("for c in(0,1):",a)])
exec(s[s.index("def piano"):b]);exec(s[s.index("def ding"):s.index("for a in(.10,10.72")]);exec(s[s.index("def key("):s.index("put(fx,boom(34,2.4),2.18")])
WHITE=seg(17.92,30.62,.01,.01);RED=1-WHITE
hum=np.sin(2*np.pi*50*t)*.5+np.sin(2*np.pi*100*t)*.35;tl=flt(np.sign(np.sin(2*np.pi*100*t)),[700,5200],'band')
for c in(0,1):      # a low room, the hum of the red lamp; a neon tube when the white light is on
    amb[:,c]+=flt(r.normal(size=N),120)*.30*seg(-1,35.8,.1,.5)+hum*.010*RED*seg(-1,35.8,.1,.5)+tl*.0045*WHITE+flt(r.normal(size=N),[250,900],'band')*.014*seg(-1,35.8,.1,.5)
rr=np.random.default_rng(6)
def bub(at,g,pan=0):f=rr.uniform(420,1300);d=rr.uniform(.03,.07);q=T(d);put(fx,np.sin(2*np.pi*(f*q+f*3.*q*q))*np.sin(np.pi*q/d)*np.exp(-q*22),at,g,pan)
def slosh(at,d=1.1,g=.16,pan=0):      # the tray is tipped, the liquid runs over the paper
    q=T(d);e=np.sin(np.pi*np.clip(q/d,0,1))**1.5;put(fx,(flt(r.normal(size=len(q)),[260,1500],'band')*(.7+.3*np.sin(2*np.pi*7*q))+.45*flt(r.normal(size=len(q)),[1800,5200],'band')*e)*e,at,g,pan)
    for _ in range(int(d*11)):bub(at+rr.uniform(.1,d),g*rr.uniform(.15,.5),pan+rr.uniform(-.3,.3))
def drop(at,g=.12,pan=0):q=T(.16);f=rr.uniform(760,1100);put(fx,np.sin(2*np.pi*(f*q+2600*q*q))*np.exp(-q*38),at,g,pan);put(fx,flt(r.normal(size=len(q)),[2500,8000],'band')*np.exp(-q*130),at,g*.35,pan)
def tick(at,g=.05):q=T(.03);put(fx,(flt(r.normal(size=len(q)),[2200,6500],'band')+.5*np.sin(2*np.pi*2100*q))*np.exp(-q*210),at,g,-.45)
def sheet(at,g=.13):q=T(.38);put(fx,flt(r.normal(size=len(q)),[900,6500],'band')*np.sin(np.pi*q/.38)**2*(.55+.45*np.sin(2*np.pi*(17*q+30*q*q))),at,g,.2)
slosh(.0,.9,.34);put(fx,boom(36,1.8),.02,.40)
for a_ in(1.25,2.45,3.6):slosh(a_,1.0,.13)
a_=.45
while a_<4.5:tick(a_);a_+=.5
put(fx,boom(32,3.),2.52,.85);put(mus,braam(26),2.52,.26)
for a_ in(5.1,6.5,7.9):slosh(a_,.9,.06,-.1)
for a_,p in((5.6,.5),(7.2,-.5),(8.3,.3)):drop(a_,.06,p)
sheet(8.72);slosh(9.0,.9,.26);put(fx,boom(34,2.2),9.95,.55);slosh(10.05,.8,.1)
sheet(10.72,.16)
for a_,p in((11.05,-.4),(11.75,.4),(12.35,0),(13.05,-.2),(13.6,.5)):drop(a_,.15,p)
put(fx,boom(31,3.2),11.55,.70);put(mus,braam(25),11.55,.16)
for k in range(5):      # her heart
    for o_,g_ in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),13.95+k*.74+o_,.44*g_)
def switch(at,g=1.):
    for o_,f in((0,1700),(.028,1150)):q=T(.07);put(fx,(flt(r.normal(size=len(q)),[900,6000],'band')*np.exp(-q*120)+.7*np.sin(2*np.pi*f*q)*np.exp(-q*140)+.8*np.sin(2*np.pi*170*q)*np.exp(-q*60)),at+o_,.42*g,.2)
switch(17.5)
for a_,d_ in((17.55,.08),(17.75,.08),(17.92,.35)):q=T(d_);put(fx,flt(np.sign(np.sin(2*np.pi*100*q)),[600,6000],'band')*np.exp(-q*7)+.6*np.sin(2*np.pi*2480*q)*np.exp(-q*40),a_,.13)
put(fx,boom(30,3.2),17.94,.75);put(mus,braam(25),17.94,.24)
key(20.18,1.3);put(fx,riser(.95),20.2,.22);put(fx,boom(31,3.),21.15,.80);put(mus,braam(26),21.15,.20)
q=T(.5);put(fx,flt(r.normal(size=len(q)),[500,5000],'band')*np.sin(np.pi*q/.5)**2,22.9,.10,-.1);put(fx,boom(34,2),23.65,.42)
key(26.22,2.);ding(26.27,(81,),.06);key(26.78,1.3)
for a_,m in((27.17,79),(27.47,83),(27.79,86)):ding(a_,(m,),.055)
put(fx,riser(.65),28.47,.20);put(fx,boom(37,3),29.14,.85)
for k,m in enumerate((74,78,81,86,90)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),29.16+k*.07,.065,-.4+.2*k)
switch(30.6);slosh(31.45,1.0,.30);slosh(32.6,1.,.13);slosh(33.7,.9,.08)
a_=31.9
while a_<33.2:tick(a_,.04);a_+=.5
bell(33.45,.026,(86,93,98));put(fx,boom(36.7,4),35.75,.6)
# D minor in the red room, a pulse while she works, D major when the bride comes up
for a,ms,d in((0,(38,50,57),2.9),(2.5,(34,46,53,57),2.8),(4.6,(38,50,57,60,65),4.9),(9.0,(43,50,58,62),2.5),(10.9,(34,46,53,57,60),3.5),(13.9,(31,43,50,58),3.9),(17.94,(33,45,49,55),2.9),(20.15,(38,50,57,60),1.6),(21.15,(34,46,53,58),3.4),(24.0,(31,43,50,58),2.6),(26.2,(45,52,57,61),2.6),(28.2,(45,52,57,62),1.5),(29.14,(38,50,57,62,66),2.4),(31.3,(43,50,59,62),2.4),(33.1,(38,50,57,62,66,69),3.),(35.75,(38,45,50,57,62,66,69),3.6)):
    w=a>29;put(mus,pad(ms,d,1300 if w else 620),a,.21,-.25);put(mus,pad(ms,d,1150 if w else 540),a+.02,.21,.25)
def bass(a,m,g=.16):q=T(.24);put(mus,flt(np.sign(np.sin(2*np.pi*nt(m)*q)),420)*np.exp(-q*18),a,g,0)
a=20.2;k=0
while a<28.6:bass(a,(38,38,45,38,41,38,45,43)[k%8]-(4 if 21.1<a<24 else 0),.10+.006*(a-20.2));a+=.29;k+=1
for a,m,g in((.05,74,.45),(.75,69,.3),(1.5,65,.3),(2.52,58,.5),(3.4,65,.35),(4.7,69,.45),(5.4,74,.35),(6.1,77,.4),(6.8,76,.35),(7.5,72,.35),(8.2,69,.35),(9.1,67,.4),(9.95,62,.4),(11.0,65,.4),(11.55,70,.5),(12.3,74,.35),(13.1,69,.35),(14.0,62,.45),(15.0,58,.35),(16.1,55,.4),(18.0,61,.45),(19.0,67,.35),(21.2,70,.4),(22.2,65,.35),(23.65,62,.45),(24.5,67,.35),(25.6,69,.4),(26.5,73,.35),(27.8,76,.4),(29.16,74,.6),(29.6,78,.5),(30.1,81,.4),(31.5,79,.4),(32.1,83,.4),(32.7,86,.4),(33.4,78,.55),(33.9,81,.5),(34.5,86,.45),(35.1,90,.35),(35.77,62,.6),(35.77,74,.5),(36.3,78,.45),(36.8,81,.45),(37.2,86,.3)):put(mus,piano(m),a,g*.38,(m-73)/22)
for i,a in enumerate([.25,2.75,4.85,9.15,11.2,14.15,17.95,20.17,21.3,23.3,25.62,29.3,30.72,33.55,34.8,35.8]):
    x,_=sf.read(f'k{i}.wav');x=flt(x,75,'high');x=x+.18*flt(x,220)+.18*flt(x,4600,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
exec(s[s.index("def verb"):s.index("env=")])
env=np.interp(t,[0,2.4,2.52,4.5,4.7,8.9,10.9,13.8,17.0,17.3,17.92,17.94,20,21.05,21.15,25,28.5,29.0,29.14,31,33,35.6,35.75,37.95],[.7,.6,1.1,.8,.9,.9,.85,.95,.8,.12,.12,1.1,.8,.6,1.1,.85,.85,.3,1.15,.9,1.,.85,1.2,1.])[:,None]
m=amb*.42*du+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/.7,0,1)[:,None]*np.clip(t/.02,0,1)[:,None];sf.write('mix_ep09.wav',m/abs(m).max()*.94,S)
