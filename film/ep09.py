# Film 09 "Photo 0412": a wedding photographer develops photo 0412 and a stranger's passport comes up. Picture.
from ep07 import *
import ep07 as E7
TOTAL=37.95
SUB=[(.25,2.4,'Photo 0412|should be a bride.'),(2.75,4.4,'This is a stranger’s|passport.'),(4.85,6.35,'I’m a wedding photographer.'),(6.5,8.8,'Couples send me everything,|through my app.'),(9.15,10.65,'The next one|is a contract.'),(11.2,13.55,'Then a baby. Nobody|knows about it yet.'),(14.15,16.85,'One folder for every couple.|It was faster.'),(17.95,19.95,'If I can see all this,|who else can?'),(20.15,21.15,'I scan the app.'),(21.3,22.95,'Eighty-two.|One problem.'),(23.3,25.4,'Anyone can list the files.|Anyone.'),(25.65,28.5,'One fix. Every couple|gets a private folder.'),(29.3,30.1,'One hundred.'),(30.7,32.2,'Lights off.|Once more.'),(33.55,34.35,'There she is.'),(34.8,35.55,'Some pictures')]
subs=[]
for a,b,s in SUB:
    f=F(HF,60,580);i=Image.new('L',(W,190),0);d=ImageDraw.Draw(i);ls=s.split('|')
    for k,l in enumerate(ls):d.text((W/2,(45 if len(ls)>1 else 70)+k*74),l,font=f,fill=255,anchor='mm')
    m=np.array(i);subs.append((a,b,m,np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),13).astype(np.float32)*1.35,0,255)))
def sub(im,t):
    for a,b,m,sh in subs:
        if a-.05<=t<b+.15:
            y=1400;k=ss(a-.05,a+.12,t)*(1-ss(b,b+.15,t));q=im[y:y+190];x=q.astype(np.float32)*(1-(sh[...,None]/255.)*.78*k);x=x*(1-m[...,None]/255.*k)+np.array((238,244,248))*(m[...,None]/255.*k);im[y:y+190]=x.astype(np.uint8)
    return im
# ---- the pictures, black and white, 880x1200; 1 = white paper
TW9,TH9=880,1200;q9=np.random.default_rng(9)
def bw(im,lo,hi,g=1.):x=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;return np.clip((x-lo)/(hi-lo),0,1)**g
def crop9(n,x,y,w,tw,th):im=cv2.imread(n+'.png');h=int(w*th/tw);return cv2.resize(im[y:y+h,x:x+w],(tw,th),interpolation=cv2.INTER_AREA)
def framed(x,b=34):o=np.ones((TH9,TW9),np.float32);o[b:-b,b:-b]=cv2.resize(x,(TW9-2*b,TH9-2*b),interpolation=cv2.INTER_AREA)*.93+.02;return o
def pilf(i):return np.array(i).astype(np.float32)/255
def passport():
    i=Image.new('L',(TW9,TH9),236);d=ImageDraw.Draw(i)
    for k in range(60):
        pts=[(x,k*22-40+26*math.sin(x/70.+k*.35)+10*math.sin(x/23.)) for x in range(0,TW9+10,10)];d.line(pts,fill=214,width=2)
    d.rectangle((0,0,TW9,210),fill=44);d.text((TW9/2,108),'PASSPORT',font=F(HF,146,760),fill=250,anchor='mm')
    a=bw(crop9('o_cold',160,470,850,440,560),.03,.62,.9);i.paste(Image.fromarray((a*225+12).astype(np.uint8)),(50,268));d.rectangle((50,268,490,828),outline=60,width=5)
    for k,(l,v) in enumerate((('Name','••••••••'),('Born','••.••.••••'),('Number','•••••••'),('Address','••••••••'))):y=300+k*138;d.text((528,y),l,font=F(HF,42,520),fill=96,anchor='lm');d.text((528,y+58),v,font=F(HF,54,720),fill=24,anchor='lm')
    for k,l in enumerate(('P<XXX••••••<<••••••<<<<<','•••••••<<•••••••••<<<<<<')):d.text((50,948+k*96),l,font=F(HM,54,560),fill=30,anchor='lm')
    return pilf(i)
def contract():
    i=Image.new('L',(TW9,TH9),240);d=ImageDraw.Draw(i);d.text((70,130),'CONTRACT',font=F(HF,128,780),fill=18,anchor='lm');d.line((70,220,810,220),fill=30,width=6);y=290
    for l,v in(('Between','•••••• and ••••••'),('Salary','••••• a month')):d.text((70,y),l,font=F(HF,46,520),fill=96,anchor='lm');d.text((290,y),v,font=F(HF,50,680),fill=24,anchor='lm');y+=84
    r=random_=np.random.default_rng(2)
    for p in range(2):
        y+=26
        for k in range(5 if p<2 else 2):d.rounded_rectangle((70,y,70+(740 if k<4 and (p<2 or k<1) else 420)-int(r.integers(0,60)),y+15),7,fill=132);y+=38
    d.line((70,1090,400,1090),fill=60,width=4);d.line((480,1090,810,1090),fill=60,width=4)
    for x0,s in((84,1),(500,5)):
        u=np.linspace(0,1,120);x=x0+270*u+16*np.sin(u*31+s);yy=1050-44*np.sin(u*23+s)*np.exp(-u*1.2)-10*np.sin(u*57);d.line(list(zip(x,yy)),fill=20,width=6,joint='curve')
    return pilf(i)
def scan12():      # an ultrasound picture
    h,w=TH9,TW9;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);cx,cy=w/2,-40.;R=np.hypot(xx-cx,yy-cy);A=np.arctan2(xx-cx,yy-cy);fan=np.clip((.64-np.abs(A))*60,0,1)*np.clip((R-190)/6,0,1)*np.clip((1130-R)/6,0,1)
    n=q9.normal(size=(h,w)).astype(np.float32);sp=np.zeros((h,w),np.float32)
    for s,k in((1.5,1.),(3.2,.8),(16,.5)):b=cv2.GaussianBlur(n,(0,0),s*1.7,sigmaY=s);sp+=k*b/b.std()
    sp=np.clip(.5+sp*.13,0,1);el=lambda x,y,a,b,r=0:(lambda X,Y:np.hypot((X*math.cos(r)+Y*math.sin(r))/a,(-X*math.sin(r)+Y*math.cos(r))/b))(xx-x,yy-y)
    sac=el(450,660,300,215,-.08);bg=.30*np.ones((h,w),np.float32);bg=bg*(1-np.exp(-np.clip(sac-1,0,9)*9)*0);bg=np.where(sac<1,.055,bg);bg+=.35*np.exp(-((sac-1.02)/.055)**2)
    head=el(300,650,108,98,-.2);body=el(500,712,150,84,.12);prof=el(262,712,34,24,.5);arm=el(395,600,74,17,-.65);arm2=el(352,560,28,17,.2);leg=el(640,628,92,26,-.75);leg2=el(700,560,60,18,.35);x=bg
    for e,v in((body,.70),(leg,.70),(leg2,.68),(arm,.80),(arm2,.80),(head,.74),(prof,.74)):m=np.clip((1-e)*9,0,1);x=x*(1-m)+v*m;x+=.32*np.exp(-((e-.93)/.07)**2)*np.clip((1.08-e)*20,0,1)
    x=x-.30*np.clip((1-el(296,640,64,54,-.2))*5,0,1)
    x+=.25*np.exp(-((np.abs(yy-(738+.12*(xx-500)))/7)**2))*(np.abs(xx-500)<120)*(np.sin(xx/7.)>0)
    x=np.clip(x*(.45+1.1*sp),0,1)*fan;x=cv2.GaussianBlur(x,(0,0),2.2)*1.25;i=Image.fromarray((np.clip(x,0,1)*245+4).astype(np.uint8));d=ImageDraw.Draw(i);d.text((50,1108),'Week 12',font=F(HF,64,640),fill=235,anchor='lm');d.text((830,1108),'••••••',font=F(HF,54,640),fill=200,anchor='rm');return framed(pilf(i))
def door9():return framed(bw(crop9('g_hall',560,560,560,TW9,TH9),.02,.42,.8))
def bed9():return framed(bw(crop9('w_bed3',90,420,980,TW9,TH9),.03,.75,.9))
CP9=cv2.imread('r_couple.png') if os.path.exists('r_couple.png') else cv2.resize(cv2.imread('q_couple.png'),(880,1200))
c9=bw(CP9,.14,.90,1.45);T9=dict(couple=framed(c9),flip=framed(c9[:,::-1]),her=framed(cv2.resize(c9[330:1010,0:499],(TW9,TH9))),him=framed(cv2.resize(c9[300:1000,366:879],(TW9,TH9))),passp=passport(),contr=contract(),baby=scan12(),door=door9(),bed=bed9(),blank=np.ones((TH9,TW9),np.float32))
nzd=cv2.resize(nz[1],(TW9,TH9))
DLY=np.zeros((TH9,TW9),np.float32);DLY[:225]=1;DLY[225:850,505:]=.55;DLY[880:]=.75;DLY=cv2.GaussianBlur(DLY,(0,0),9)      # the word comes last
def dev(tex,a):      # a picture coming up in the developer: darkest parts first, in clouds
    D_=1-tex;return 1-D_*np.clip((a*2.3-(1-D_)*.75-nzd*.45)/.8,0,1)**1.1
LN={}
def pquads(n):
    if n not in LN:p=n+'.prints.json';LN[n]=(np.float32(json.load(open(p))),np.load(('ix_' if os.path.exists('ix_'+n+'.npy') else 'mm_')+n+'.npy'))
    return LN[n]
def hang(n,tx,key=None):      # lay pictures on the white sheets of a plate, once
    k=('hang',n,key or tuple(tx.items()))
    if k in C:return C[k]
    im=g(n)[0].astype(np.float32);Q,ix=pquads(n);sc=im.shape[1]/BW
    for j,t_ in tx.items():
        q=Q[j];M=cv2.getPerspectiveTransform(np.float32([[0,0],[TW9,0],[TW9,TH9],[0,TH9]]),np.float32([q[3],q[2],q[1],q[0]]));w=np.linalg.norm(q[2]-q[3]);tex=cv2.GaussianBlur(T9[t_],(0,0),max(.1,TW9/w*.35));a=cv2.warpPerspective(tex,M,(BW,BH),flags=cv2.INTER_LINEAR,borderValue=1.);m=cv2.GaussianBlur((ix==20+j).astype(np.float32),(0,0),.9);im=im*(1-m[...,None]*(1-np.clip(a*.96+.04,0,1)[...,None]))
    C[k]=np.clip(im,0,255).astype(np.uint8);return C[k]
def ripple(t,hit=0.):      # displacement of the liquid
    s=1+hit*2.2;x=(3.2*np.sin(vy/97+t*2.7)+2.1*np.sin((vx+vy)/61-t*3.4)+1.2*np.sin(vx/33+t*5.1))*s;y=(3.0*np.sin(vx/83-t*2.3)+2.0*np.sin((vx-vy)/57+t*3.1)+1.1*np.sin(vy/31-t*4.6))*s;return x,y
def caust(t):
    a=cv2.remap(nz[0],np.mod(vx*.62+8*np.sin(vy/110+t)+t*17,255).astype(np.float32),np.mod(vy*.62+t*11,511).astype(np.float32),cv2.INTER_LINEAR);b=cv2.remap(nz[0],np.mod(vx*.52+90-t*13,255).astype(np.float32),np.mod(vy*.50+9*np.sin(vx/90-t*1.3)-t*15+200,511).astype(np.float32),cv2.INTER_LINEAR);return np.exp(-np.abs(a-b)*11)
def bath(tex,t,z,cx,cy,hit=0.):      # the tray, filmed from above; tex is what is on the paper right now
    n='r_tray';im=g(n)[0];Q,ix=pquads(n);q=Q[0];ro=7*math.sin(t*2.5)+3*math.sin(t*1.3+1);cx+=ro*.5/z;k=1/z;cx=min(max(cx,W/2*k),BW-W/2*k);cy=min(max(cy,H/2*k),BH-H/2*k);A=np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]])
    b=cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_CUBIC).astype(np.float32)
    if n not in LM:LM[n]=(cv2.GaussianBlur((ix==20).astype(np.float32),(0,0),1.1),)
    M=np.vstack([A,[0,0,1]])@cv2.getPerspectiveTransform(np.float32([[0,0],[TW9,0],[TW9,TH9],[0,TH9]]),np.float32([q[3],q[2],q[1],q[0]]))
    a=cv2.warpPerspective(tex,M,(W,H),flags=cv2.INTER_AREA,borderValue=1.);dx,dy=ripple(t,hit);a=cv2.remap(a,(vx+dx).astype(np.float32),(vy+dy).astype(np.float32),cv2.INTER_LINEAR,borderValue=1.)
    mm=cv2.warpAffine(LM[n][0],A,(W,H));c=caust(t);l=b.max(2);wet=np.clip((l-22)/60,0,1)
    o=b*(1-mm*(1-np.clip(a*.955+.045,0,1)))[...,None];o=o*(1+(c-.22)*(.13+.22*hit)*mm)[...,None]+(c**2.2)[...,None]*np.array((10,16,60),np.float32)*(mm*(.28+.7*hit))[...,None];return np.clip(o,0,255).astype(np.uint8)
TQ=None
def tq():
    global TQ
    if TQ is None:TQ=pquads('r_tray')[0][0].mean(0)
    return TQ
GRD=np.array([255*np.clip((x/255.)**.93*1.03,0,1) for x in range(256)],np.uint8)
def red(o,k=1.):return np.clip(cv2.LUT(o,GRD)*(k*(1-.40*np.clip((vy-1290)/280,0,1)))[...,None],0,255).astype(np.uint8)
def cool(o,k=1.):return np.clip(o*(k*(1-.45*np.clip((vy-1290)/260,0,1)))[...,None]*np.array((1.02,1.,.965)),0,255).astype(np.uint8)
WED={1:'couple',2:'her',3:'flip',4:'him',5:'couple',6:'flip',0:'passp'};STR={1:'door',2:'baby',3:'passp',4:'contr',5:'bed',6:'bed',0:'bed'};PHS={1:'contr',2:'baby',3:'passp',4:'door'};LIN={1:'passp',2:'baby',3:'contr'}
# ---- the phone lies on other people's papers
PB.clear();PB.update((n,cv2.cvtColor(np.array(Image.open(f'p_{n}_phone.png').convert('RGB')),cv2.COLOR_RGB2BGR)) for n in('run','bad','ok','run2'))
def pg(n,y,clock,t=0,mark=None,press=None):
    if n!='run':return pscr(n,y,clock,t,mark,press)
    a=PB['run2'];PB['run2']=PB['run'];o=pscr('run2',y,clock,t);PB['run2']=a;return o
PH9=None
def ph9(scr,t,z,ytop=104,gain=1.14,bz=0):
    global PH9
    if PH9 is None:q=np.float32(json.load(open('r_phone.quad.json')));PH9=(q[:,0].mean(),q[:,1].min());g('r_phone');C['r_phone']=(hang('r_phone',PHS),C['r_phone'][1])
    o,mm=shot('r_phone',scr,z,PH9[0]+(.9*math.sin(t*1.3)+bz)/z,PH9[1]+(960-ytop+1.1*math.sin(t*1.1+1))/z,gain,.03,pm2,.85);return np.clip(o*(1-(1-LOW))[...,None]*mm+o*(1-.5*(1-LOW)/.86)[...,None]*(1-mm),0,255).astype(np.uint8)
def agent9(t,t0):
    BG=(17,19,25);q=Dr(BG);status(q,'21:52');q.t((380,150),'AI coding tool',FF(HF,46,640),(232,236,243),'mm');q.line((0,204,PW,204),(44,50,60));f=FF(HF,45,500);u=t-t0;k=ss(.02,.2,u);y=250+(1-k)*60
    q.rr((92,y,724,y+330),40,fill=(44,66,112));[q.t((126,y+58+j*70),l,f,(238,242,250),'lm') for j,l in enumerate(('NEURAVON Scan checked','my live app and found:','Anyone can list the files','in 1 storage bucket. …'))]
    for a,j,s in((.40,0,'client-files: private'),(.70,1,'One folder per couple'),(1.02,2,'Deployed 21:57')):
        k=ss(a,a+.12,u)
        if k>0:y=650+j*124+(1-k)*30;c=lambda v:tuple(int(BG[0]+(z-BG[0])*k) for z in v);q.el((48,y-32,112,y+32),c((24,168,92)));q.line((64,y+1,76,y+14),c((255,255,255)),6);q.line((76,y+14,98,y-12),c((255,255,255)),6);q.t((140,y),s,FF(HF,54,620),c((240,243,248)),'lm')
    return q.bgr()
DROP=[(q9.random()*.86+.07,q9.random(),q9.random()) for _ in range(9)]
def drips(o,t):      # water falling from the prints
    m=np.zeros((H,W),np.uint8)
    for x,p,v in DROP:
        u=(t*(.8+.3*v)+p*1.7)%1.7
        if u<.45:y=1165+2600*u*u;cv2.line(m,(int(x*W),int(y)),(int(x*W),int(y-14-110*u)),220,4,cv2.LINE_AA)
    return addl(o,cv2.GaussianBlur(m,(0,0),1.6),(.10,.16,.95))
def motes(o,t,c=(.10,.14,.55)):
    d=np.zeros((H,W),np.uint8)
    for x,y,r,f,v in dust:cv2.circle(d,(int(x+22*math.sin(t*.5+f)+t*8*v)%W,int(y-13*t*v+9*math.sin(t+f))%H),int(r),int(95*(.4+.6*abs(math.sin(t*.9+f)))),-1,cv2.LINE_AA)
    return addl(o,cv2.GaussianBlur(d,(0,0),1.5),c)
FW9=50/36*BH;FF9=58/36*BH;FL9=44/36*BH
def wide(im,t,p,dx0=.010):
    return warp(im,g('r_wide')[1],FW9,dx=dx0*(1-2*p),dy=0,dz=.02+.10*p,zoom=1.0+.05*p,breath=.7*math.sin(t*1.7),br=1/2.25,pan=handheld(t))
SHOW=T9['passp']
def frame(i):
    t=i/FPS
    if t<4.6:      # it comes up in the bath: first a face, then the word
        a=.42+.95*ss(-.2,1.9,t)-DLY*1.15*(1-ss(1.75,3.15,t));p=t/4.6;o=bath(dev(T9['passp'],a),t,1.10+.10*ss(0,4.6,t)+.05*math.exp(-abs(t-2.5)*5),tq()[0],tq()[1]+70,.9*math.exp(-t*2.2));o=red(o,1.10);o=finish(o,i,.10)
    elif t<9.0:
        p=(t-4.6)/4.4;o=wide(hang('r_wide',WED,'wed'),t,p);o=motes(red(o,1.14),t);o=finish(o,i,.15)
    elif t<10.9:
        a=.34+1.0*ss(8.9,10.0,t);p=(t-9)/1.9;o=bath(dev(T9['contr'],a),t,1.20-.06*p,tq()[0]+10,tq()[1]+40,.8*math.exp(-(t-9)*3));o=red(o,1.10);o=finish(o,i,.10)
    elif t<13.9:
        p=(t-10.9)/3.;e=ss(10.9,12.6,t);o=warp(hang('r_line',LIN,'lin'),g('r_line')[1],FL9,dx=.002*p,dy=0,dz=.01+.02*p,zoom=1.09+.09*p,pan=-46*(1-e)+handheld(t));o=drips(red(o,1.10),t);o=finish(o,i,.11)
    elif t<17.1:
        iv=g('r_cold')[1];im=blink('r_cold',t,(15.45,));p=(t-13.9)/3.2;o=warp(im,iv,FF9,dx=-.004+.008*p,dy=0,dz=.004+.014*p,zoom=1.02+.09*p,breath=1.2*math.sin(t*1.9),br=1/.82,pan=handheld(t)*.8);o=red(o,1.30);o=finish(o,i,.10)
    elif t<20.1:      # the white light comes on
        p=(t-17.1)/3.;on=0 if t<17.55 else .75 if t<17.63 else .05 if t<17.75 else 1 if t<17.83 else .3 if t<17.92 else 1
        A=hang('r_wide',STR,'str') if on<1 else None;B=hang('r_widew',STR,'strw');im=B if on==1 else mixw(A,B,on);o=wide(im,t,p,-.008);o=(red(o,1.14) if on<.5 else cool(o,1.0+.35*math.exp(-max(0,t-17.92)*6)));o=finish(o,i,.15 if on<.5 else .07)
    elif t<25.55:
        k=ss(21.12,21.2,t);p=(t-20.1)/5.45;y=6+884*ss(22.85,23.45,t)
        s=mixw(pg('run',6,'21:49',t),pg('bad',6,'21:49'),k) if k<1 else pg('bad',y,'21:49',t,((26,948,330,1002),(60,150,255),ss(23.6,23.8,t)))
        o=ph9(s,t,1.20+.06*p)
        if k>0:o=np.clip(o+np.array((3,26,40),np.float32)*(k*(.12+.9*math.exp(-(t-21.15)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.09)
    elif t<26.75:
        pr=ss(26.18,26.26,t)*(1-ss(26.36,26.6,t));y=1090+110*ss(25.55,25.95,t);p=(t-25.55)/1.2;o=ph9(pg('bad',y,'21:50',t,((46,1281,168,1319),(61,255,200),ss(26.22,26.3,t)),((107,1300),pr) if pr>0 else None),t,1.26+.03*p);o=finish(o,i,.09)
    elif t<28.4:p=(t-26.75)/1.65;o=ph9(agent9(t,26.75),t,1.22+.04*p);o=finish(o,i,.07)
    elif t<30.3:
        k=ss(29.1,29.18,t);p=(t-28.4)/1.9;s=mixw(pg('run2',6,'21:58',t),pg('ok',6,'21:58'),k);o=ph9(s,t,1.20+.03*p+.07*ss(29.1,30.2,t),104-40*ss(29.05,30.2,t))
        if k>0:o=np.clip(o+np.array((8,34,22),np.float32)*(k*(.35+.8*math.exp(-(t-29.14)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.10)
    elif t<31.5:
        p=(t-30.3)/1.2;off_=t>=30.68;o=wide(hang('r_wide' if off_ else 'r_widew',STR,'str' if off_ else 'strw'),t,.5+.4*p);o=red(o,1.14*ss(30.62,31.0,t)) if off_ else cool(o);o=finish(o,i,.15 if off_ else .07)
    elif t<34.6:
        a=.14+.40*ss(31.6,32.7,t)+.75*ss(32.3,33.7,t);p=(t-31.5)/3.1;o=bath(dev(T9['couple'],a),t,1.10+.12*ss(31.5,34.6,t),tq()[0],tq()[1]+70,.9*math.exp(-(t-31.5)*2.4));o=red(o,1.12+.06*ss(33,34,t));o=finish(o,i,.11)
    elif t<35.75:
        iv=g('r_smile')[1];im=blink('r_smile',t,(35.3,));p=(t-34.6)/1.15;o=warp(im,iv,FF9,dx=.003-.006*p,dy=0,dz=.012-.004*p,zoom=1.07-.03*p,breath=1.3*math.sin(t*1.7),br=1/.82,pan=handheld(t)*.8);o=red(o,1.26);o=finish(o,i,.10)
    else:
        u=t-35.75;pi=Image.new('RGB',(W,H),(4,4,5));d=ImageDraw.Draw(pi);mx=lambda c,a:tuple(int(4+(v-4)*a) for v in c);f=F(HF,92,640)
        for k,(s,a) in enumerate((('Some pictures',-.9),('are only',.03),('for two people.',.03))):
            q=ss(a,a+.3,u) if a>0 else 1;d.text((W/2,650+k*112+(1-q)*18),s,font=f,fill=mx((243,246,244),q),anchor='mm')
        q=ss(.65,1.0,u)
        if q>0:
            w=F(HF,60,700);n=F(HF,60,400);tw=w.getlength('NEURAVON ')+n.getlength('Scan');x=W/2-(tw+92)/2;d.rounded_rectangle((x,1130,x+68,1198),17,fill=mx((200,255,61),q));cx,cy=x+34,1166;c=mx((11,13,2),q)
            d.arc((cx-22,cy-22,cx+22,cy+22),180,360,fill=c,width=7);d.arc((cx-11,cy-11,cx+11,cy+11),180,360,fill=c,width=6);d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c);d.line((cx,cy,cx+13,cy+16),fill=c,width=7)
            d.text((x+92,1165),'NEURAVON',font=w,fill=mx((243,246,244),q),anchor='lm');d.text((x+92+w.getlength('NEURAVON '),1165),'Scan',font=n,fill=mx((163,171,179),q),anchor='lm');d.text((W/2,1270),'neuravon-scan.vercel.app',font=F(HM,40,450),fill=mx((200,255,61),q),anchor='mm')
        o=finish(cv2.cvtColor(np.array(pi),cv2.COLOR_RGB2BGR),i,.35)
        if t>37.6:o=tint(o,1-ss(37.6,37.92,t))
    return sub(o,t)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(x) for x in sys.argv[2:]];im=[cv2.resize(frame(int(x*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in ts];k=6;rows=[np.hstack((im[a:a+k]+[np.zeros_like(im[0])]*k)[:k]) for a in range(0,len(im),k)];cv2.imwrite('sheet.jpg',np.vstack(rows))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','format=yuv420p','-c:v','libx264','-b:v','9M','-maxrate','13M','-bufsize','18M','-preset','medium','-g','24','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
