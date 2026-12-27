s=open('ep03_score.py').read();a=s.index("nt=lambda");exec(s[:a].replace('default_rng(33)','default_rng(55)').replace('D=37.4','D=37.6'))
b=s.index("# a small shop");exec(s[a:s.index("for c in(0,1):",a)])
exec(s[s.index("def piano"):b]);exec(s[s.index("def buzz"):s.index("for a in(.10,10.72")]);exec(s[s.index("def key("):s.index("def bell")])
exec(s[s.index("def knock"):s.index("put(fx,boom(34,2.4),2.18")])
# an office at the end of the day: air vent, far traffic, a wall clock
for c in(0,1):amb[:,c]+=flt(r.normal(size=N),150)*.24*seg(-1,33.7,.05,.5)+flt(r.normal(size=N),[250,1100],'band')*.016*(1+.4*np.sin(t*.7+c*2))*seg(-1,33.7,.05,.5)
def tock(at,g=1.,hi=True):      # the clock
    q=T(.07);x=flt(r.normal(size=len(q)),[2200,7000],'band')*np.exp(-q*220)+.8*np.sin(2*np.pi*(2350 if hi else 1900)*q)*np.exp(-q*150)+.7*np.sin(2*np.pi*310*q)*np.exp(-q*90);put(fx,x,at,.16*g,.15)
for k in range(0,34):
    a=k+.02
    g=.55 if a<2.9 else .8 if a<5.5 else .5 if a<11 else 1.7 if a<12.7 else .5 if a<20 else 0 if a<28.4 else 0 if a<30 else .4
    if 24.6<a<26:g=1.0
    if g:tock(a,g,k%2)
for k in range(3):
    for j in range(9):tock(20.25+1.45*k+.88+j*.063,1.0,j%2)      # the minutes run
for j,a in enumerate((28.55,29.24)):tock(a,2.2,j%2)
def bell6(at,g):
    for k,(m,d_) in enumerate(((62,1.4),(74,1.8),(81,2.4),(86,3.4))):q=T(2.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*d_)*np.minimum(1,q/.003),at,g/(1+k*.7),.1)
bell6(29.93,.12)
def ringtone(at):
    for j,m in enumerate((76,81,76,81)):q=T(.16);put(fx,(np.sin(2*np.pi*nt(m)*q)+.35*np.sin(4*np.pi*nt(m)*q))*np.sin(np.pi*q/.16)**.6,at+j*.105,.055,.2)
for a in(.08,1.55):buzz(a,.40,.30);buzz(a+.54,.40,.30);ringtone(a+.02)
buzz(18.12,.36,.3);ding(18.15,(88,93),.06);buzz(30.05,.30,.2);ding(30.08,(86,93),.07)
# music: D minor pulse under the clock, D major when it is safe
for a,ms,d in((0,(38,50,57),3.6),(2.9,(41,53,57,60),3.6),(5.5,(43,50,58,62),3.),(7.6,(37,49,52,56),4.),(11.0,(38,50,53,57),3.2),(13.7,(34,46,53,56),4.9),(18.0,(39,51,55,58),3.),(20.2,(38,50,57,62),2.4),(21.7,(41,53,57,62),2.4),(23.1,(43,55,58,62),2.6),(26.05,(38,50,57,62,66),3.2),(29.9,(43,50,59,62,66),3.2),(32.0,(45,52,57,61,64),2.6),(33.75,(38,45,50,57,62,66,69),4.2)):
    w=a>26 or 2.5<a<5;put(mus,pad(ms,d,1250 if w else 640),a,.21,-.25);put(mus,pad(ms,d,1100 if w else 560),a+.02,.21,.25)
def bass(a,m,g=.17):q=T(.24);put(mus,flt(np.sign(np.sin(2*np.pi*nt(m)*q)),420)*np.exp(-q*18),a,g,0)
a=11.02;k=0
while a<25.4:
    if not 13.5<a<14.3:bass(a,(38,38,45,38,41,38,45,43)[k%8]+(1 if 18<a<20 else 0),.13+.006*max(0,a-18));
    a+=.25 if a>20.2 else .5;k+=1
for a,m,g in((3.1,69,.4),(4.0,72,.4),(4.7,77,.35),(5.8,74,.35),(6.6,70,.35),(7.8,61,.45),(8.9,68,.4),(9.9,64,.4),(11.1,69,.35),(14.0,56,.5),(15.2,65,.4),(16.3,68,.4),(17.2,72,.35),(18.4,67,.4),(19.3,70,.35),(20.3,74,.35),(21.75,77,.38),(23.2,79,.4),(24.0,82,.35),(26.08,74,.6),(26.4,78,.5),(26.75,81,.5),(29.95,67,.5),(30.7,74,.45),(31.3,78,.45),(32.1,73,.45),(32.7,76,.45),(33.2,81,.4),(33.8,62,.6),(33.8,74,.5),(34.5,78,.45),(35.1,81,.45),(36.15,86,.4)):put(mus,piano(m),a,g*.36,(m-73)/22)
put(fx,boom(33,2.6),7.58,.55)
for k in range(4):      # heartbeat
    for o,g_ in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),7.8+k*.82+o,.42*g_)
key(12.62,1.6);put(fx,riser(1.0),12.75,.24);put(fx,boom(31,3),13.77,.9);put(mus,braam(26),13.77,.32);put(fx,boom(37,1.6),16.35,.3);put(fx,boom(34,2),18.1,.35)
def whip(at):q=T(.26);put(fx,flt(r.normal(size=len(q)),[500,5000],'band')*np.sin(np.pi*q/.26)**2,at,.16,-.2)
for k in range(3):
    a=20.25+1.45*k;whip(a-.05);key(a+.38,1.8);ding(a+.42,(81+2*k,),.05);knock(a+.88,.35)
put(fx,riser(1.3),24.55,.22)
put(fx,boom(37,3),26.03,.75)
for k,m in enumerate((74,78,81,86,90)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),26.05+k*.07,.06,-.4+.2*k)
key(27.72,2.0);q=T(.5);put(fx,flt(r.normal(size=len(q)),[700,6000],'band')*(q/.5)**1.5*np.exp(-q*3),27.78,.34,.2);ding(27.86,(86,93),.05)
put(fx,boom(36.7,4),33.75,.7)
for i,a in enumerate([.35,3.15,5.8,7.95,9.4,11.1,14.0,15.1,18.45,20.35,21.8,23.25,25.1,27.3,30.7,32.45,33.9]):
    x,_=sf.read(f'e{i}.wav');x=flt(x,85,'high');x=x+.22*flt(x,240)+.18*flt(x,4600,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
exec(s[s.index("def verb"):s.index("env=")])
env=np.interp(t,[0,2.8,3.1,7.4,7.6,11,13.4,13.6,13.8,18,20.2,25.2,25.5,26.0,26.05,28.3,28.5,29.85,29.95,33.6,33.8,37.6],[.5,.55,.85,.8,.9,.8,.8,.3,1.1,.75,.9,1.05,.10,.10,1.1,.8,.0,.0,.95,.95,1.2,1.])[:,None]
nb=np.interp(t,[0,25.35,25.5,25.98,26.05,28.4,28.5,29.9,30,37.6],[1,1,.4,.4,1,1,.5,.5,1,1])[:,None]
m=amb*.32*du*nb+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/.9,0,1)[:,None]*np.clip(t/.03,0,1)[:,None];sf.write('mix_ep05.wav',m/abs(m).max()*.94,S)
