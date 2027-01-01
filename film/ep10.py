# Film 10 "Nine Hundred Good Evenings": a night guard hears the talking guide greet an empty museum; one script asks it nine hundred questions and he pays for every answer. Picture.
from ep08 import *
import ep08 as E8
TOTAL=37.95
SUB=[(.15,1.6,'“Good evening!|How can I help?”'),(1.75,3.95,'Two in the morning.|Who is it talking to?'),(4.25,6.45,'I’m the night guard.|I built that guide.'),(6.95,8.7,'It answers every question.'),(8.85,10.45,'I never asked how many.'),(13.0,15.25,'One visitor.|Nine hundred questions.'),(15.45,16.95,'He isn’t even|in the building.'),(17.05,18.65,'And I pay|for every answer.'),(18.85,19.75,'So I scan it.'),(20.0,21.6,'Eighty-four.|Sounds fine.'),(21.8,23.75,'No limit.|It would talk all night.'),(24.25,26.65,'One fix. Twenty a minute.|Then it rests.'),(27.25,28.15,'One hundred.'),(28.4,30.1,'“Too many questions.|Good night.”'),(30.85,32.95,'Nine a.m.|One real question.'),(33.55,34.75,'That one’s on me.'),(34.95,35.5,'Be kind to visitors.')]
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
yb,xb=np.mgrid[0:BH,0:BW].astype(np.float32)
# ---- what the guides show: warm paper, dark letters (1160x1360)
GW,GH=1160,1360;INK2,SOFT=(52,30,12),(150,112,70);CR0,CR1=(255,236,202),(255,214,158)
_b=np.linspace(0,1,GH)[:,None,None];CREAM=Image.fromarray((np.array(CR0)*(1-_b)+np.array(CR1)*_b).repeat(GW,1).astype(np.uint8))
class Gd:
    def __init__(s,foot='Ask me anything'):
        s.i=CREAM.copy();s.d=ImageDraw.Draw(s.i);s.el((64,58,148,142),(196,98,22));s.d.arc((84,82,128,126),200,340,fill=(255,240,214),width=8);s.d.ellipse((99,98,113,112),fill=(255,240,214));s.t((176,101),'Museum guide',62,640,INK2,'lm');s.d.line((64,190,GW-64,190),fill=(226,186,130),width=4)
    def t(s,p,x,z,w,c,a='mm',f=HF):s.d.text(p,x,font=F(f,z,w),fill=c,anchor=a)
    def el(s,b,c):s.d.ellipse(b,fill=c)
    def bgr(s):return cv2.cvtColor(np.array(s.i),cv2.COLOR_RGB2BGR)
GC10={}
def greet(t,t0s):      # Good evening! - and it says it again
    u=min([t-a for a in t0s if t>=a] or [9]);k=ss(0,.16,u) if u<9 else 1;key=('g',round(k,2),int(t*FPS)%24 if u<1.5 else -1)
    if key not in GC10:
        q=Gd();c=lambda v:tuple(int(245-(245-z)*k) for z in v);y=(1-k)*36;q.t((GW/2,520+y),'Good',232,760,c(INK2));q.t((GW/2,750+y),'evening!',232,760,c(INK2));q.t((GW/2,985+y),'How can I help?',112,520,c((120,74,30)))
        for j in range(9):h=16+(58*abs(math.sin(t*13+j*1.1)) if u<1.5 else 0);q.d.rounded_rectangle((GW/2-200+j*50-10,1180-h,GW/2-200+j*50+10,1180+h),10,fill=(214,112,30))
        GC10[key]=q.bgr()
    return GC10[key]
def night():
    if 'n' not in GC10:q=Gd();q.t((GW/2,500),'Too many',190,760,INK2);q.t((GW/2,690),'questions.',190,760,INK2);q.t((GW/2,950),'Good night!',150,620,(176,84,18));GC10['n']=q.bgr()
    return GC10['n']
def log10(t,t0):      # the list of tonight: one name, again and again
    q=Gd();u=t-t0;n=903+int(u*8.2);a=ss(.05,.25,u);b=ss(1.05,1.25,u);q.d.rounded_rectangle((64,232,500,560),40,fill=(255,247,230));q.d.rounded_rectangle((528,232,GW-64,560),40,fill=(255,247,230) if b<.5 else (206,58,30));q.t((110,302),'Visitors',62,560,SOFT,'lm');q.t((110,446),'1',200,760,INK2,'lm');cb=(255,240,220) if b>=.5 else SOFT;q.t((574,302),'Questions',62,560,cb,'lm');q.t((574,446),str(n),200,760,(255,255,255) if b>=.5 else INK2,'lm')
    o=(u*8.2)%1;L=Image.new('RGB',(GW,760),0);L.paste(CREAM.crop((0,590,GW,1350)));d=ImageDraw.Draw(L)
    for j in range(7):
        y=20+(j+o-1)*124;d.rounded_rectangle((64,y,GW-64,y+104),30,fill=(255,247,230));d.text((104,y+52),'Visitor 1',font=F(HF,58,680),fill=INK2,anchor='lm');d.text((384,y+52),'online',font=F(HF,50,520),fill=(196,98,22),anchor='lm');d.text((600,y+52),'hi',font=F(HF,64,680),fill=INK2,anchor='lm');s_=14*60+38+int(np.floor(u-(j-1)/8.2));d.text((GW-104,y+52),f'02:{s_//60:02d}:{s_%60:02d}',font=F(HM,50,500),fill=SOFT,anchor='rm')
    q.i.paste(L,(0,590));return q.bgr()
ASK='did the t-rex have friends?'
def child(t,t0):
    u=t-t0;n=int(np.clip((u-.30)*19,0,len(ASK)));r=ss(2.0,2.2,u);key=('c',n,round(r,2),int(u*2.5)%2 if r<=0 else 0)
    if key not in GC10:
        q=Gd();q.d.rounded_rectangle((130,250,GW-64,560),56,fill=(196,98,22));f=F(HF,104,660);tx=ASK[:n]+('|' if r<=0 and int(u*2.5)%2==0 else '');l1,l2=tx[:14],tx[14:];q.t((186,346),l1,104,660,(255,248,232),'lm');q.t((186,466),l2,104,660,(255,248,232),'lm')
        if r>0:
            c=lambda v:tuple(int(CR1[i]+(z-CR1[i])*r) for i,z in enumerate(v));y=(1-r)*40;q.d.rounded_rectangle((64,620+y,GW-130,1250+y),56,fill=c((255,250,238)))
            for j,l in enumerate(('Maybe!','Footprints show','tyrannosaurs walking','side by side.')):q.t((120,715+j*146+y),l,118 if j==0 else 80,760 if j==0 else 560,c(INK2),'lm')
        GC10[key]=q.bgr()
    return GC10[key]
# ---- light: pictures are mixed the way light adds up
LI={}
def li(n):
    if n not in LI:LI[n]=(g(n)[0].astype(np.float32)/255)**2.2
    return LI[n]
GAM=(np.linspace(0,1,4096)**(1/2.2)*255).astype(np.uint8)
def enc(x):return GAM[(np.clip(x,0,1)*4095).astype(np.int32)]
SQ10={}
def scrq(n,k):
    if (n,k) not in SQ10:q=np.float32(json.load(open(n+'.scr.json'))[k]);ix=cv2.dilate((np.load('mm_'+n+'.npy')==7+k).astype(np.uint8),np.ones((5,5)));p=np.zeros((BH,BW),np.uint8);cv2.fillConvexPoly(p,np.int32(np.round((q.mean(0)+(q-q.mean(0))*1.004)*16)),255,cv2.LINE_AA,4);SQ10[(n,k)]=(q,cv2.GaussianBlur(p.astype(np.float32)/255*ix,(0,0),.7))      # the outline is drawn, the index pass only hides what stands in front
    return SQ10[(n,k)]
def kshot(im,pic,z,cx,cy,on=1.,gain=1.,n='a_k1',refl=.10):      # flat camera on the nearest guide, its screen laid on at output size
    k=1/z;hw,hh=W/2*k,H/2*k;cx=min(max(cx,hw),BW-hw);cy=min(max(cy,hh),BH-hh);A=np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]);b=cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_CUBIC).astype(np.float32);q,m=scrq(n,0)
    M=np.vstack([A,[0,0,1]])@cv2.getPerspectiveTransform(np.float32([[0,0],[GW,0],[GW,GH],[0,GH]]),np.float32([q[3],q[2],q[1],q[0]]));a=cv2.warpPerspective(pic,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);mm=np.clip(cv2.warpAffine(m,A,(W,H)),0,1)[...,None]*min(1,on*8);return np.clip(b*(1-mm)+(a*gain*on*np.array((.90,.845,.86),np.float32))*mm,0,255).astype(np.uint8)
def kq():return np.float32(json.load(open('a_k1.scr.json'))[0]).mean(0)
def li1():      # the near guide also throws a little of its light up at the skull
    if 'k1+' not in LI:x=li('a_k1');m=np.exp(-(((xb-400)/260)**2+((yb-330)/330)**2))+.55*np.exp(-(((xb-270)/260)**2+((yb-900)/330)**2));b=x.mean(2);z=np.load('zz_a_k1.npy');m=m*cv2.GaussianBlur((z<9.5).astype(np.float32),(0,0),1.2);LI['k1+']=np.clip(x+(b*m)[...,None]*np.array((.35,1.0,1.9),np.float32)*1.5,0,1)
    return LI['k1+']
# ---- the hall: seven guides, each with its own share of the light
RT=None
def hall10(st,pics):
    global RT
    if RT is None:
        o=[(cv2.imread(f'a_only{k}.png').astype(np.float32)/255)**2.2 for k in range(7)];o=[cv2.GaussianBlur(x.mean(2),(0,0),2.0)+1e-5 for x in o];s=sum(o);RT=([cv2.resize(x/s,(BW,BH),interpolation=cv2.INTER_LINEAR)[...,None] for x in o],np.clip(li('a_h1')-li('a_h0'),0,1))
    key=('hl',tuple(round(float(x),2) for x in st))
    if key not in LI:
        for q in [q for q in LI if isinstance(q,tuple) and len(LI)>8]:del LI[q]
        LI[key]=enc(li('a_h0')+RT[1]*sum(w*float(a) for w,a in zip(RT[0],st)))
    im=LI[key].astype(np.float32)
    for k in range(7):
        if st[k]<=.01:continue
        q,m=scrq('a_h1',k);x0,y0=np.maximum(q.min(0).astype(int)-6,0);x1,y1=q.max(0).astype(int)+7;x1=min(x1,BW);M=cv2.getPerspectiveTransform(np.float32([[0,0],[GW,0],[GW,GH],[0,GH]]),np.float32([q[3],q[2],q[1],q[0]])-np.float32([x0,y0]));w=np.linalg.norm(q[2]-q[3]);p=cv2.GaussianBlur(pics[k],(0,0),max(.1,GW/w*.38));a=cv2.warpPerspective(p,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);mm=m[y0:y1,x0:x1][...,None]*min(1.,st[k]*6);im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-mm)+a*np.array((.90,.83,.845),np.float32)*min(1.,float(st[k]))*mm
    return np.clip(im,0,255).astype(np.uint8)
WAKE=(10.55,11.42,11.02,12.0,11.74,12.22,12.38);SLEEP=(30.05,29.72,29.90,29.36,29.54,29.02,29.18)
def flick(a,t):u=t-a;return 0. if u<0 else .55 if u<.05 else .15 if u<.10 else 1.
FH10=33/36*BH;FT10=34/36*BH;FF10=58/36*BH
def hcam(im,t,dx,dz,zoom,pan=0):return warp(im,g('a_h1')[1],FH10,dx=dx,dy=0,dz=dz,zoom=zoom,breath=.7*math.sin(t*1.7),br=1/4.7,pan=pan+handheld(t))
# ---- the torch
PATH=np.array([(4.0,150,1560),(4.45,230,1420),(5.05,330,1180),(5.6,640,860),(6.2,690,800),(6.9,640,850)])
yb,xb=np.mgrid[0:BH,0:BW].astype(np.float32)
def torch(t):
    x=np.interp(t,PATH[:,0],PATH[:,1])+9*math.sin(t*5.1)+5*math.sin(t*9.3);y=np.interp(t,PATH[:,0],PATH[:,2])+8*math.sin(t*4.3+1)+4*math.sin(t*11.);r=np.hypot(xb-x,(yb-y)*.96);R=360;m=np.clip((R-r)/95,0,1);m=m*m*(3-2*m)*(.80+.28*np.exp(-(r/130)**2)+.14*np.exp(-((r-R*.66)/42)**2))+.03*np.exp(-(r/900)**2);return enc(li('a_t0')*.40+np.clip(li('a_t1')-li('a_t0'),0,1)*m[...,None]*1.15)
# ---- the phone: the real mobile dashboard
PB.clear();PB.update((n,cv2.cvtColor(np.array(Image.open(f'q_{n}_phone.png').convert('RGB')),cv2.COLOR_RGB2BGR)) for n in('run','bad','ok','run2'))
PQ=None
def ph10(scr,t,z,ytop=112,gain=1.06,bz=0):
    global PQ
    if PQ is None:q=np.float32(json.load(open('a_phone.quad.json')));PQ=(q[:,0].mean(),q[:,1].min())
    sx,sy=.9*math.sin(t*1.3)+.5*math.sin(t*2.9),1.1*math.sin(t*1.1+1);o,mm=shot('a_phone',scr,z,PQ[0]+(sx+bz)/z,PQ[1]+(960-ytop+sy)/z,gain,.05,pm2,1.12);return np.clip(o*LOW[...,None]*mm+o*(1-.45*(1-LOW)/.86)[...,None]*(1-mm),0,255).astype(np.uint8)
def agent10(t,t0):
    BG=(17,19,25);q=Dr(BG);status(q,'02:24');q.t((380,150),'AI coding tool',FF(HF,46,640),(232,236,243),'mm');q.line((0,204,PW,204),(44,50,60));f=FF(HF,45,500);u=t-t0;k=ss(.02,.2,u);y=250+(1-k)*60
    q.rr((92,y,724,y+330),40,fill=(44,66,112));[q.t((126,y+58+j*70),l,f,(238,242,250),'lm') for j,l in enumerate(('NEURAVON Scan checked','my live app and found:','No rate limit on the','chatbot. …'))]
    for a,j,s in((.75,0,'20 messages a minute'),(1.35,1,'2,000 letters at most'),(1.95,2,'Deployed 02:30')):
        k=ss(a,a+.12,u)
        if k>0:y=650+j*124+(1-k)*30;c=lambda v:tuple(int(BG[0]+(z-BG[0])*k) for z in v);q.el((48,y-32,112,y+32),c((24,168,92)));q.line((64,y+1,76,y+14),c((255,255,255)),6);q.line((76,y+14,98,y-12),c((255,255,255)),6);q.t((140,y),s,FF(HF,54,620),c((240,243,248)),'lm')
    return q.bgr()
def motes(o,t,c):
    d=np.zeros((H,W),np.uint8)
    for x,y,r,f,v in dust:cv2.circle(d,(int(x+22*math.sin(t*.5+f)+t*8*v)%W,int(y-13*t*v+9*math.sin(t+f))%H),int(r),int(110*(.4+.6*abs(math.sin(t*.9+f)))),-1,cv2.LINE_AA)
    return addl(o,cv2.GaussianBlur(d,(0,0),1.5),c)
def frame(i):
    t=i/FPS
    if t<4.0:      # a dark hall. Something wakes up and says hello
        on=.0 if t<.08 else .5 if t<.13 else .12 if t<.19 else 1.;pu=.10*math.exp(-abs(t-3.0)*6) if t>=2.96 else 0;im=enc(li('a_k0')*.9+np.clip(li1()-li('a_k0'),0,1)*(on+pu));p=t/4;c=kq();o=kshot(im,greet(t,(.16,2.96)),.945+.13*p+.02*ss(0,.5,t),576+(c[0]-576)*.62*p,1010-60*p,on);o=lift(o,1.10);o=finish(o,i,.11)
    elif t<6.75:
        p=(t-4)/2.75;o=warp(torch(t),g('a_t1')[1],FT10,dx=-.010+.020*p,dy=0,dz=.02+.06*p,zoom=.99+.06*p,pan=handheld(t)*2);o=lift(o,1.10);o=motes(o,t,(.10,.14,.16));o=finish(o,i,.12)
    elif t<10.5:
        iv=g('a_cold')[1];im=blink('a_cold',t,(8.05,9.7));p=(t-6.75)/3.75;o=warp(im,iv,FF10,dx=-.004+.008*p,dy=0,dz=.004+.014*p,zoom=.965+.07*p,breath=1.2*math.sin(t*1.9),br=1/.75,pan=handheld(t)*.8);o=lift(o,1.28);o=finish(o,i,.08)
    elif t<12.9:
        st=[flick(a,t) for a in WAKE];im=hall10(st,[greet(t,(a+.06,)) for a in WAKE]);p=(t-10.5)/2.4;o=hcam(im,t,0,0,.965+.075*p);o=lift(o,1.26);o=finish(o,i,.13)
    elif t<17.0:
        p=(t-12.9)/4.1;c=kq();e=1-math.exp(-p*3);o=kshot(g('a_k1')[0],log10(t,12.9),1.48+.10*p,c[0]-4,c[1]+150+20*p,1.,.98);o=lift(o,1.06);o=finish(o,i,.07)
    elif t<18.8:
        st=[.80+.20*abs(math.sin(t*(7+k)+k*1.7)) for k in range(7)];im=hall10([round(x*8)/8 for x in st],[greet(t,(17.0+.13*k,17.9+.11*k)) for k in range(7)]);p=(t-17)/1.8;o=hcam(im,t,0,0,1.20+.09*p,-62);o=lift(o,1.26);o=finish(o,i,.13)
    elif t<23.85:
        k=ss(19.88,19.96,t);p=(t-18.8)/5.05;y=6+1312*ss(21.55,22.15,t)
        s=mixw(pg('run',6,'02:20',t),pg('bad',6,'02:20'),k) if k<1 else pg('bad',y,'02:20',t,((27,1398,268,1438),(60,150,255),ss(22.25,22.45,t)))
        o=ph10(s,t,1.58+.06*p)
        if k>0:o=np.clip(o+np.array((3,26,40),np.float32)*(k*(.18+.9*math.exp(-(t-19.9)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.09)
    elif t<24.55-.35:
        pr=1.;y=1318+112*ss(23.85,24.0,t);o=ph10(pg('bad',y,'02:21',t,((44,1620,170,1660),(61,255,200),1.),((107,1640),ss(23.98,24.04,t))),t,1.64);o=finish(o,i,.09)
    elif t<26.75:p=(t-24.2)/2.55;o=ph10(agent10(t,24.1),t,1.60+.05*p);o=finish(o,i,.07)
    elif t<28.3:
        k=ss(27.12,27.2,t);p=(t-26.75)/1.55;s=mixw(pg('run2',6,'02:31',t),pg('ok',6,'02:31'),k);o=ph10(s,t,1.60+.12*p,112-60*ss(27.1,28.1,t))
        if k>0:o=np.clip(o+np.array((8,34,22),np.float32)*(k*(.4+.8*math.exp(-(t-27.16)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.10)
    elif t<30.6:      # one after another they go to sleep
        st=[1-ss(a,a+.10,t) for a in SLEEP];im=hall10(st,[night()]*7);p=(t-28.3)/2.3;o=hcam(im,t,0,0,1.06-.09*p);o=lift(o,1.26);o=finish(o,i,.13)
    elif t<33.45:
        p=(t-30.6)/2.85;c=kq();o=kshot(g('a_kd')[0],child(t,30.6),1.0+.10*p,576+(c[0]-576)*.62*p,985-40*p,1.,.96,'a_kd');o=motes(lift(o,1.24),t,(.30,.42,.55));o=finish(o,i,.05)
    elif t<35.55:
        iv=g('a_smile')[1];im=blink('a_smile',t,(34.7,));p=(t-33.45)/2.1;o=warp(im,iv,FF10,dx=.003-.006*p,dy=0,dz=.012-.004*p,zoom=1.0-.035*p,breath=1.3*math.sin(t*1.7),br=1/.75,pan=handheld(t)*.8+26);o=lift(o,1.13);o=finish(o,i,.07)
    else:
        u=t-35.55;pi=Image.new('RGB',(W,H),(4,4,5));d=ImageDraw.Draw(pi);mx=lambda c,a:tuple(int(4+(v-4)*a) for v in c);f=F(HF,92,640)
        for k,(s,a) in enumerate((('Be kind to visitors.',-.9),('Count them anyway.',.95))):
            q=ss(a,a+.3,u) if a>0 else 1;d.text((W/2,700+k*124+(1-q)*18),s,font=f,fill=mx((243,246,244),q),anchor='mm')
        q=ss(.45,.8,u)
        if q>0:
            w=F(HF,60,700);n=F(HF,60,400);tw=w.getlength('NEURAVON ')+n.getlength('Scan');x=W/2-(tw+92)/2;d.rounded_rectangle((x,1130,x+68,1198),17,fill=mx((200,255,61),q));cx,cy=x+34,1166;c=mx((11,13,2),q)
            d.arc((cx-22,cy-22,cx+22,cy+22),180,360,fill=c,width=7);d.arc((cx-11,cy-11,cx+11,cy+11),180,360,fill=c,width=6);d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c);d.line((cx,cy,cx+13,cy+16),fill=c,width=7)
            d.text((x+92,1165),'NEURAVON',font=w,fill=mx((243,246,244),q),anchor='lm');d.text((x+92+w.getlength('NEURAVON '),1165),'Scan',font=n,fill=mx((163,171,179),q),anchor='lm');d.text((W/2,1270),'neuravon-scan.vercel.app',font=F(HM,40,450),fill=mx((200,255,61),q),anchor='mm')
        o=finish(cv2.cvtColor(np.array(pi),cv2.COLOR_RGB2BGR),i,.35)
        if t>37.65:o=tint(o,1-ss(37.65,37.93,t))
    return sub(o,t)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(x) for x in sys.argv[2:]];im=[cv2.resize(frame(int(x*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in ts];k=6;rows=[np.hstack((im[a:a+k]+[np.zeros_like(im[0])]*k)[:k]) for a in range(0,len(im),k)];cv2.imwrite('sheet.jpg',np.vstack(rows))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','format=yuv420p','-c:v','libx264','-b:v','9M','-maxrate','13M','-bufsize','18M','-preset','medium','-g','24','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
