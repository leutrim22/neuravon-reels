s=open('ep03_score.py').read();a=s.index("nt=lambda");exec(s[:a].replace('default_rng(33)','default_rng(66)').replace('D=37.4','D=38.0'))
b=s.index("# a small shop");exec(s[a:s.index("for c in(0,1):",a)])
exec(s[s.index("def piano"):b]);exec(s[s.index("def buzz"):s.index("for a in(.10,10.72")]);exec(s[s.index("def key("):s.index("def bell")])
exec(s[s.index("def knock"):s.index("put(fx,boom(34,2.4),2.18")])
KT=[(0,8.6),(29.3,34.6)]
kit=sum(seg(x,y,.04,.06) for x,y in KT)      # sound of the kitchen: fridge, garden birds, a clock
for c in(0,1):
    amb[:,c]+=(flt(r.normal(size=N),130)*.16+.012*np.sin(2*np.pi*100*t)+flt(r.normal(size=N),[400,2400],'band')*.010)*kit
    amb[:,c]+=(flt(r.normal(size=N),120)*.26+flt(r.normal(size=N),[250,900],'band')*.012)*np.clip(1-kit,0,1)*seg(-1,34.7,.05,.5)
def birds(a0,a1,g):
    for i in range(int((a1-a0)*2.2)):
        a=a0+r.random()*(a1-a0-.5);f=r.uniform(3000,4700)
        for j in range(r.integers(2,5)):q=T(.07+.05*r.random());put(fx,np.sin(2*np.pi*(f*q+r.uniform(-1,1)*5000*q*q))*np.sin(np.pi*q/q[-1])**2,a+j*.12,g,r.uniform(-.8,.8))
birds(0,2.3,.020);birds(4.95,7.,.018);birds(29.3,34.5,.024)
def tapg(at,g=1.):      # a fingertip on glass
    q=T(.16);x=np.sin(2*np.pi*(150*q+16*(1-np.exp(-q*60))))*np.exp(-q*34)+.30*flt(r.normal(size=len(q)),[900,4200],'band')*np.exp(-q*120)+.25*np.sin(2*np.pi*1150*q)*np.exp(-q*70);put(fx,x,at,.75*g,.08)
def pop(at,f=520,g=.12,pan=0):q=T(.10);put(fx,np.sin(2*np.pi*(f*q+(1500 if f>400 else -900)*q*q))*np.exp(-q*36),at,g,pan)
def glassring(at,m,g=.07,pan=0):
    q=T(2.2)
    for h,a_ in((1,1),(2.76,.5),(5.4,.25)):put(fx,np.sin(2*np.pi*nt(m)*h*q)*np.exp(-q*(1.6+h))*np.minimum(1,q/.002),at,g*a_,pan)
tapg(.25,1.25);ding(.33,(84,88,91),.06);ding(1.45,(88,91,96),.045)
for k in range(9):      # nine photos go, one by one, falling notes
    a=2.62+.17*(k*4%9);pop(a+.05,640-34*(k*4%9),.17,(-.5,0,.5)[k%3]);put(mus,piano(84-2*(k*4%9)),a+.04,.10,(-.5,0,.5)[k%3])
put(fx,boom(33,2.6),4.27,.62)
for k in range(2):
    for o,g_ in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),7.05+k*.82+o,.40*g_)
buzz(8.55,.0+.3,.16)
# glass studio
glassring(12.5,74,.05,-.2);q=T(1.9);put(fx,flt(r.normal(size=len(q)),[250,2600],'band')*np.sin(np.pi*q/1.9)**2,13.55,.20,.2);glassring(14.0,81,.05,.4);glassring(15.5,69,.045,-.3)
put(fx,riser(.9),16.27,.24);tapg(17.17,1.5);glassring(17.18,86,.08,-.4);glassring(17.47,62,.11,.4);put(fx,boom(32,3),17.46,.95)
for k in range(9):a=17.65+.11*(k*4%9);pop(a+.04,520-22*(k*4%9),.14,.35)
put(fx,boom(35,2),18.78,.35)
# scan
a=19.3
while a<20.0:key(a,1.1);a+=r.choice([.08,.1,.13,.18])
put(fx,boom(37,2),20.12,.5);ding(20.14,(81,86),.06)
def whip(at):q=T(.26);put(fx,flt(r.normal(size=len(q)),[500,5000],'band')*np.sin(np.pi*q/.26)**2,at,.16,-.2)
whip(22.3);put(fx,boom(31,3),23.02,.85);put(mus,braam(26),23.02,.26);whip(24.45);key(24.98,2.);ding(25.02,(86,),.05)
key(26.05,1.5);put(fx,boom(37,3),26.45,.75)
for k,m in enumerate((74,78,81,86,90)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),26.47+k*.07,.06,-.4+.2*k)
glassring(27.4,74,.05,-.3);knock(27.72,1.3);put(fx,boom(40,1.4),27.72,.5);glassring(27.73,69,.07,.4)
for k in range(9):a=29.45+.10*k;pop(a+.05,460+30*k,.13,(-.5,0,.5)[k%3]);put(mus,piano(74+(0,2,4,7,9,12,14,16,19)[k]),a+.04,.11,(-.5,0,.5)[k%3])
tapg(31.85,1.25);ding(31.93,(84,88,91),.05)
put(fx,boom(36.7,4),34.6,.7)
# music: G major in the kitchen, B minor under the glass, G again when the photos return
for a,ms,d in((0,(43,55,59,62),3.0),(2.4,(40,52,55,59),3.2),(4.8,(36,48,55,64),2.9),(6.9,(40,52,55,59),2.6),(8.5,(36,48,52,55),4.4),(12.4,(35,47,54,59),3.6),(15.2,(34,46,53,58),2.8),(17.45,(33,45,52,58),2.6),(19.2,(35,47,54,57),3.4),(22.2,(34,46,53,57),2.9),(24.4,(38,50,57,62),2.6),(26.45,(43,55,59,62,66),3.4),(29.3,(36,48,55,59,64),2.6),(31.2,(38,50,57,62,66),2.4),(33.0,(43,55,59,62,67),2.4),(34.6,(43,50,55,59,62,67,71),3.4)):
    w=a>26 or a<2 or 4<a<6;put(mus,pad(ms,d,1300 if w else 620),a,.21,-.25);put(mus,pad(ms,d,1150 if w else 540),a+.02,.21,.25)
def bass(a,m,g=.15):q=T(.24);put(mus,flt(np.sign(np.sin(2*np.pi*nt(m)*q)),420)*np.exp(-q*18),a,g,0)
a=12.5;k=0
while a<26.3:
    if not(16.9<a<17.4):bass(a,(35,35,42,35,38,35,42,40)[k%8],.10+.005*(a-12.5))
    a+=.5 if a<19.2 else .29;k+=1
for a,m,g in((.4,71,.35),(1.0,74,.35),(1.7,79,.3),(5.0,76,.35),(5.7,72,.35),(6.3,67,.35),(7.1,71,.45),(7.9,67,.4),(8.8,64,.45),(9.8,67,.4),(10.7,72,.4),(11.6,71,.4),(12.6,66,.4),(13.7,71,.4),(14.7,74,.4),(15.8,70,.4),(18.0,69,.4),(18.8,64,.35),(20.2,71,.4),(21.2,74,.35),(22.4,70,.4),(23.3,65,.45),(24.6,69,.4),(25.4,74,.4),(26.5,79,.55),(26.9,83,.45),(27.8,74,.45),(28.6,78,.4),(30.9,76,.45),(31.4,79,.4),(32.3,81,.4),(33.05,83,.5),(33.6,79,.45),(34.1,86,.4),(34.65,67,.6),(34.65,79,.5),(35.5,83,.45),(36.4,86,.45),(37.0,91,.3)):put(mus,piano(m),a,g*.36,(m-73)/22)
for i,a in enumerate([.45,2.5,5.1,7.2,8.85,10.5,12.75,14.0,17.05,19.4,21.15,22.4,24.65,27.55,29.45,31.1,33.15,34.75,36.02]):
    x,_=sf.read(f'f{i}.wav');x=flt(x,85,'high');x=x+.22*flt(x,240)+.18*flt(x,4600,'high')
    if i==3:x=flt(x,[260,3600],'band')      # her voice, on the phone
    x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*(.14 if i!=3 else .125);put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
exec(s[s.index("def verb"):s.index("env=")])
env=np.interp(t,[0,2.3,2.5,7,8.6,12.4,16.8,17.1,17.45,19.2,22,26.3,26.45,29,29.3,34.5,34.7,38],[.75,.75,.7,.8,.85,.85,.9,.25,1.1,.8,.8,1.,1.1,.9,1.,1.,1.2,1.])[:,None]
nb=np.interp(t,[0,16.8,17.05,17.2,38],[1,1,.2,1,1])[:,None]
m=amb*.36*du*nb+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/.8,0,1)[:,None]*np.clip(t/.03,0,1)[:,None];sf.write('mix_ep06.wav',m/abs(m).max()*.94,S)
