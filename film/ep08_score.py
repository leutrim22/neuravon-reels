# Film 08 sound: snow and wind outside, a ticking stove, the locks of four doors, one piano.
s=open('ep03_score.py').read();a=s.index("nt=lambda");exec(s[:a].replace('default_rng(33)','default_rng(88)').replace('D=37.4','D=37.95'))
b=s.index("# a small shop");exec(s[a:s.index("for c in(0,1):",a)])
exec(s[s.index("def piano"):b]);exec(s[s.index("def buzz"):s.index("for a in(.10,10.72")]);exec(s[s.index("def key("):s.index("def bell")])
exec(s[s.index("def bell"):s.index("put(fx,boom(34,2.4),2.18")])
HALL=seg(12.65,15.85,.05,.05)+seg(18.5,21.4,.05,.05);ROOM=1-HALL
for c in(0,1):      # wind round the house, louder in the corridor; the stove
    w=flt(r.normal(size=N),[180,700],'band');g_=.55+.45*np.sin(t*.55+c*.6)*np.sin(t*.23+1)
    amb[:,c]+=w*g_*(.050*ROOM+.13*HALL)*seg(-1,35.3,.1,.5)+flt(r.normal(size=N),120)*(.16*ROOM+.34*HALL)*seg(-1,35.3,.1,.5)
rr=np.random.default_rng(3)
for _ in range(60):
    x=rr.uniform(3.4,35)
    if HALL[int(x*S)]<.5:q=T(.02);put(amb,flt(rr.normal(size=len(q)),[1500,6000],'band')*np.exp(-q*300),x,rr.uniform(.05,.22),rr.uniform(-.7,.7))
def slide(a,b_,g=.05):      # a finger dragging over glass, a tiny tick for every word
    q=T(b_-a);put(fx,flt(r.normal(size=len(q)),[900,3800],'band')*np.sin(np.pi*np.clip(q/(b_-a),0,1))**.6,a,g)
    for k in range(11):put(fx,np.sin(2*np.pi*(1300+40*k)*T(.03))*np.exp(-T(.03)*150),a+.05+(b_-a-.1)*k/10,.07)
buzz(.02,.24,.26);key(.22,1.4);slide(.62,2.35);put(fx,boom(33,2.8),2.36,.75);put(mus,braam(26),2.36,.20)
bell(4.1,.018,(86,93));knock(5.6,.05)
q=T(.4);put(fx,flt(r.normal(size=len(q)),[500,4000],'band')*np.sin(np.pi*q/.4)**2,7.62,.10);put(fx,boom(36,2.),7.72,.35)
put(fx,boom(32,2.2),10.1,.45)
for k in range(4):key(10.57+k*.24,1.4);q=T(.2);put(fx,np.sin(2*np.pi*nt(62-k)*q)*np.exp(-q*16),10.57+k*.24,.12)
def lock(at,open_,pan):      # two beeps and a bolt
    for k,f in enumerate((1500,2000) if open_ else (1500,1050)):q=T(.055);put(fx,np.sin(2*np.pi*f*q)*np.minimum(1,q/.004)*np.minimum(1,(.055-q)/.01),at+k*.075,.085,pan)
    for a_,g_ in((.17,1.),(.215,.6)):q=T(.12);put(fx,flt(r.normal(size=len(q)),[300,2600],'band')*np.exp(-q*70)+1.1*np.sin(2*np.pi*(105*q-60*q*q))*np.exp(-q*42),at+a_,.55*g_,pan)
for a_,p_ in zip((13.62,13.98,14.34,14.70),(-.7,.6,-.35,.3)):lock(a_,1,p_)
for a_,p_ in zip((20.55,20.15,19.75,19.35),(-.7,.6,-.35,.3)):lock(a_,0,p_)
q=T(1.);put(fx,flt(r.normal(size=len(q)),[200,900],'band')*np.sin(np.pi*q)**2*(.5+.5*np.sin(2*np.pi*(5*q+4*q*q))),14.95,.16,.2)      # old wood
for k in range(4):
    for o_,g_ in((0,1),(.2,.65)):q=T(.3);put(fx,np.sin(2*np.pi*(44*q+4*(1-np.exp(-q*30))))*np.exp(-q*13),15.85+k*.72+o_,.44*g_)
put(fx,boom(30,3),18.92,.95);put(mus,braam(25),18.92,.30)      # somebody stands there: it is him
for k in range(5):knock(19.2+k*.46,.15+.02*k)
key(21.45,1.2);put(fx,riser(1.6),21.6,.24);put(fx,boom(31,3.),23.22,.9);put(mus,braam(25),23.22,.26)
for i in(0,.17):q=T(.12);put(fx,flt(np.sign(np.sin(2*np.pi*560*q)),1700)*np.exp(-q*14),23.22+i,.06)
q=T(.55);put(fx,flt(r.normal(size=len(q)),[500,5000],'band')*np.sin(np.pi*q/.55)**2,24.02,.10,-.1);put(fx,boom(34,2),24.8,.38)
key(26.9,2.);ding(26.95,(81,),.06);key(27.47,1.3)
for a_,m in((27.80,79),(28.03,83),(28.30,86)):ding(a_,(m,),.055)
put(fx,riser(.55),28.8,.20);put(fx,boom(37,3),29.39,.85)
for k,m in enumerate((74,78,81,86,90)):q=T(1.6);put(fx,np.sin(2*np.pi*nt(m)*q)*np.exp(-q*4),29.41+k*.07,.065,-.4+.2*k)
key(30.4,1.2);slide(30.65,31.75,.045);ding(32.05,(78,85),.07);bell(33.4,.022,(86,93,98));put(fx,boom(36.7,4),35.15,.65)
# music: B minor under the snow, a pulse while he works, D major when nothing is sent
for a,ms,d in((0,(47,54,59),2.8),(2.36,(35,47,54,58),2.4),(3.6,(47,54,59,62),4.6),(7.7,(43,50,55,59),2.9),(10.1,(42,49,54,58),3.),(12.65,(35,47,50,54),3.8),(15.85,(43,50,55,58),3.2),(18.92,(35,42,47,53),3.),(21.4,(47,54,59,62),2.4),(23.22,(43,50,55,58),3.4),(26.2,(45,52,57,61),2.2),(27.9,(45,52,57,62),1.9),(29.39,(38,50,57,62,66),2.6),(31.3,(43,50,59,62,66),2.6),(33.2,(45,52,57,61,64),2.4),(35.15,(38,45,50,57,62,66,69),3.8)):
    w=a>29 or 3<a<7;put(mus,pad(ms,d,1300 if w else 600),a,.21,-.25);put(mus,pad(ms,d,1150 if w else 520),a+.02,.21,.25)
def bass(a,m,g=.16):q=T(.24);put(mus,flt(np.sign(np.sin(2*np.pi*nt(m)*q)),420)*np.exp(-q*18),a,g,0)
a=21.5;k=0
while a<29.0:bass(a,(35,35,42,35,38,35,42,40)[k%8],.10+.006*(a-21.5));a+=.29;k+=1
for a,m,g in((.05,78,.4),(1.0,74,.3),(3.75,71,.45),(4.4,74,.35),(5.05,78,.4),(5.7,81,.35),(6.4,79,.35),(7.0,74,.35),(7.8,71,.45),(8.8,67,.4),(10.2,66,.45),(11.4,70,.4),(12.8,62,.4),(15.95,70,.45),(16.7,67,.4),(17.5,62,.4),(21.6,74,.4),(22.4,78,.35),(24.7,70,.4),(25.6,67,.35),(26.4,73,.4),(27.2,76,.4),(28.1,81,.4),(29.41,74,.6),(29.85,78,.5),(30.4,81,.5),(31.0,86,.45),(31.7,83,.45),(32.2,78,.5),(32.8,81,.4),(33.4,85,.45),(34.1,81,.4),(34.7,88,.35),(35.17,62,.6),(35.17,74,.5),(35.8,78,.45),(36.4,81,.45),(36.95,86,.3)):put(mus,piano(m),a,g*.38,(m-73)/22)
for i,a in enumerate([.30,2.15,3.70,7.80,10.20,12.75,15.95,18.75,21.50,24.0,26.40,30.35,None,33.35,35.25]):
    if a is None:continue
    x,_=sf.read(f'j{i}.wav');x=flt(x,75,'high');x=x+.20*flt(x,220)+.18*flt(x,4600,'high');x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;put(vo,np.tanh(1.5*x)/1.5,a);print(i,a,round(a+len(x)/S,2))
exec(s[s.index("def verb"):s.index("env=")])
env=np.interp(t,[0,2.3,2.36,3.5,3.7,7.6,10,12.6,12.7,15.8,18.4,18.8,18.92,21.4,23.1,23.22,26,28.8,29.25,29.39,33,35.0,35.15,37.95],[.6,.6,1.1,.8,.9,.9,.8,.8,.35,.45,.85,.15,1.1,.8,.6,1.15,.85,.85,.3,1.15,.95,.85,1.2,1.])[:,None]
m=amb*.42*du+mus*.55*du*env+fx*.62*(1-.25*np.clip(e/.06,0,1))[:,None]+vo*1.5
m=np.tanh(m*.8);m*=np.clip((D-t)/.7,0,1)[:,None]*np.clip(t/.02,0,1)[:,None];sf.write('mix_ep08.wav',m/abs(m).max()*.94,S)
