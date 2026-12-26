# Film 04 "Five Characters": a student on a night bus types /.env after every address, and one opens. Picture.
from ep02 import *
import ep01 as E1
TOTAL=37.4
SUB=[(.45,2.12,'I’m not a hacker.|I’m just bored.'),(3.25,6.15,'Same bus. Same game.|Five extra characters.'),(6.65,7.85,'Most doors are locked.'),(9.75,10.7,'This one isn’t.'),(11.05,14.05,'Every password they have.|Open, to a guy on a bus.'),(14.35,15.25,'Then I look up.'),(15.75,17.05,'My mom books with them.'),(17.55,18.6,'So I write to them.'),(19.4,20.9,'By morning,|someone reads it.'),(21.45,23.5,'They scan it.|One file, wide open.'),(24.6,26.6,'They close it.|And change every key.'),(28.15,29.85,'Next night.|Same five characters.'),(30.3,31.0,'Locked.')]
subs=[]
for a,b,s in SUB:
    f=F(HF,60,580);i=Image.new('L',(W,190),0);d=ImageDraw.Draw(i);ls=s.split('|')
    for k,l in enumerate(ls):d.text((W/2,(45 if len(ls)>1 else 70)+k*74),l,font=f,fill=255,anchor='mm')
    m=np.array(i);subs.append((a,b,m,np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),13).astype(np.float32)*1.35,0,255)))
E1.subs[:]=subs
UPS={0:690,11:690}      # these two sit on the empty part of the phone, above the keys
def sub(im,t):
    for n_,(a,b,m,sh) in enumerate(subs):
        if a-.05<=t<b+.15:
            y=UPS.get(n_,1400);k=ss(a-.05,a+.12,t)*(1-ss(b,b+.15,t));q=im[y:y+190];x=q.astype(np.float32)*(1-(sh[...,None]/255.)*.78*k);x=x*(1-m[...,None]/255.*k)+np.array((238,244,248))*(m[...,None]/255.*k);im[y:y+190]=x.astype(np.uint8)
    return im
# ---- the phone screen, drawn at double size so close-ups stay sharp
S2=2;PW,PH=760,1644
FNT={}
def FF(p,s,w):
    if (p,s,w) not in FNT:FNT[(p,s,w)]=F(p,int(s*S2),w)
    return FNT[(p,s,w)]
class Dr:
    def __init__(s,bg):s.i=Image.new('RGB',(PW*S2,PH*S2),bg);s.d=ImageDraw.Draw(s.i)
    def rr(s,b,r,**k):
        if 'width' in k:k['width']*=S2
        s.d.rounded_rectangle([v*S2 for v in b],r*S2,**k)
    def t(s,p,x,f,c,a='la'):s.d.text((p[0]*S2,p[1]*S2),x,font=f,fill=c,anchor=a)
    def line(s,b,c,w=2):s.d.line([v*S2 for v in b],fill=c,width=w*S2)
    def el(s,b,c):s.d.ellipse([v*S2 for v in b],fill=c)
    def arc(s,b,a0,a1,c,w):s.d.arc([v*S2 for v in b],a0,a1,fill=c,width=w*S2)
    def bgr(s):return cv2.cvtColor(np.array(s.i),cv2.COLOR_RGB2BGR)
FIVE='/.env'
ROWS=('qwertyuiop','asdfghjkl','zxcvbnm')
def keys(q,press):      # url keyboard; press: the key that is down
    y0=1010;q.d.rectangle([0,y0*S2,PW*S2,PH*S2],fill=(26,29,35));f=FF(HF,42,480)
    def k(x,y,w,l,sp=False):
        on=press==l;q.rr((x,y,x+w,y+112),14,fill=(255,190,60) if on else (48,53,62) if sp else (74,80,92));q.t((x+w/2,y+56),l,f if len(l)<2 else FF(HF,34,500),(20,18,10) if on else (240,243,247),'mm')
    for r,s in enumerate(ROWS):
        w=66;x=(PW-len(s)*74+8)/2
        for c in s:k(x,y0+24+r*132,w,c);x+=74
    k(10,y0+288,82,'⇧' if 0 else '',True);k(PW-92,y0+288,82,'',True);y=y0+420
    k(10,y,120,'123',True);k(140,y,96,'/');k(246,y,250,'space');k(506,y,96,'.');k(612,y,138,'go',True)
def bar(q,clock,site,n,night=True):      # status line and address bar with n of the five characters typed
    q.t((54,34),clock,FF(HF,38,600),(240,243,248));q.rr((640,42,700,70),9,outline=(200,205,215),width=3);q.rr((646,48,682,64),4,fill=(200,205,215))
    q.rr((26,112,PW-26,232),34,fill=(38,43,52));f=FF(HF,50,520);g_=FF(HF,50,720);x=62;q.t((x,173),site,f,(206,213,224),'lm');x+=f.getlength(site)/S2+1;q.t((x,173),FIVE[:n],g_,(255,196,72),'lm');return x+g_.getlength(FIVE[:n])/S2
def lockicon(q,cx,cy,c,s=1.):
    q.arc((cx-34*s,cy-88*s,cx+34*s,cy-10*s),180,360,c,int(12*s));q.d.rectangle([(cx-34*s)*S2,(cy-50*s)*S2,(cx-22*s)*S2,(cy-20*s)*S2],fill=c);q.d.rectangle([(cx+22*s)*S2,(cy-50*s)*S2,(cx+34*s)*S2,(cy-20*s)*S2],fill=c);q.rr((cx-56*s,cy-28*s,cx+56*s,cy+58*s),16*s,fill=c);q.el((cx-10*s,cy,cx+10*s,cy+20*s),(18,21,26));q.rr((cx-4*s,cy+10*s,cx+4*s,cy+34*s),3,fill=(18,21,26))
ENV=['# production','APP_NAME=booking-app','DATABASE_URL=••••••••••','ADMIN_PASSWORD=••••••••','PAYMENT_KEY=••••••••••••','EMAIL_PASSWORD=•••••••','AI_API_KEY=•••••••••••••','BACKUP_KEY=•••••••••••','SESSION_SECRET=••••••••']
def browser(t,clock,site,t0,step,go,res,kind):      # characters land at t0, t0+step...; the page answers at res
    q=Dr((18,21,26));n=int(np.clip(math.floor((t-t0)/step)+1,0,5)) if t>=t0 else 0;pr=None
    if n and t<t0+(n-1)*step+min(.17,step*.7):pr=FIVE[n-1]
    if go<=t<go+.16:pr='go'
    x=bar(q,clock,site,n)
    if t<res:
        if n<5 or t<go:
            if int(t*3.4)%2==0 or n and pr:q.rr((x+4,146,x+9,200),2,fill=(255,196,72))
        else:q.rr((26,238,26+(PW-52)*min(1,(t-go)/max(.05,res-go))*.92,244),3,fill=(110,190,255))
        q.t((PW/2,560),'',FF(HF,40,500),(90,98,112),'mm');keys(q,pr)
    elif kind=='404':
        k=ss(res,res+.12,t);c=lambda v:tuple(int(18+(z-18)*k) for z in v);lockicon(q,PW/2,600,c((150,160,176)),1.5);q.t((PW/2,800),'404',FF(HF,150,680),c((226,231,238)),'mm');q.t((PW/2,920),'Not found',FF(HF,54,480),c((146,155,170)),'mm')
    else:
        k=ss(res,res+.06,t);q.d.rectangle([0,258*S2,PW*S2,PH*S2],fill=tuple(int(18+(z-18)*k) for z in (240,242,244)))
        for j,l in enumerate(ENV):
            if t>res+.05+j*.045:q.t((34,322+j*112),l,FF(HM,42,600 if j>1 else 480),(150,156,166) if j==0 else (30,34,42) if j==1 else (176,34,24),'lm')
    return q.bgr()
MSG=['Hi. Your /.env file is public.','Anyone can read your passwords.','Please close it.']
def note(t,t0,send):
    q=Dr((18,21,26));q.t((54,34),'23:52',FF(HF,38,600),(240,243,248));q.rr((640,42,700,70),9,outline=(200,205,215),width=3);q.rr((646,48,682,64),4,fill=(200,205,215))
    q.t((40,166),'New message',FF(HF,52,660),(240,243,247),'lm');on=t>=send;q.rr((566,122,726,210),30,fill=(200,255,61) if on else (70,132,250));q.t((646,166),'Sent' if on else 'Send',FF(HF,40,640),(12,14,4) if on else (250,252,255),'mm');q.line((0,252,PW,252),(44,50,60));q.t((40,306),'To',FF(HF,40,480),(130,140,156),'lm');q.t((104,306),'hello@booking-app.example',FF(HF,40,540),(206,213,224),'lm');q.line((0,360,PW,360),(44,50,60))
    f=FF(HF,56,520);y=440;full=int(max(0,(t-t0)*62));ls=[]
    for p in MSG:ls+=wrapt(f,p,670*S2)+['']
    for l in ls:
        if not l:y+=22;continue
        s=l[:full];full-=len(l);q.t((40,y),s,f,(240,243,247),'lm');y+=74
        if full<=0:q.rr((44+f.getlength(s)/S2,y-102,49+f.getlength(s)/S2,y-46),2,fill=(110,170,255));break
    ch=('hi your env file is public anyone can read')[int(t*13)%41] if t<t0+1.5 else None;keys(q,'space' if ch==' ' else ch);return q.bgr()
pm2=cv2.resize(pm,(PW*S2,PH*S2),interpolation=cv2.INTER_LINEAR);LM={}
def shot(n,scr,z,cx,cy,gain=1.,refl=.10,rnd=None,bright=1.):      # 2D camera; the screen is laid on at output size
    im=g(n)[0];k=1/z;hw,hh=W/2*k,H/2*k;cx=min(max(cx,hw),BW-hw);cy=min(max(cy,hh),BH-hh);A=np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]])
    b=cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_CUBIC).astype(np.float32)*bright
    if n not in LM:LM[n]=(np.float32(json.load(open(n+'.quad.json'))),cv2.GaussianBlur(np.load('mm_'+DP.get(n,n)+'.npy').astype(np.float32),(0,0),1.0))
    q,m=LM[n];h,w=scr.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([q[3],q[2],q[1],q[0]]));M=np.vstack([A,[0,0,1]])@M
    a=cv2.warpPerspective(scr,M,(W,H),flags=cv2.INTER_AREA);mm=np.clip(cv2.warpAffine(m,A,(W,H),flags=cv2.INTER_LINEAR),0,1)
    if rnd is not None:mm=mm*cv2.warpPerspective(rnd,M,(W,H),flags=cv2.INTER_LINEAR)/255.
    mm=mm[...,None];return np.clip(b*(1-mm)+(a*gain+b*refl)*mm,0,255).astype(np.uint8),mm
def passing(o,mm,t,k=1.):      # street lamps sliding by outside: a warm wash that crosses the picture
    ph=(t*.62)%1.6-.3;c=ph*W*1.25;w=np.exp(-((vx+.35*vy-c-200)/330)**2)*k;w=w[...,None]*(1-mm) if mm is not None else w[...,None]
    return np.clip(o*(1+.55*w*np.array((.55,.85,1.25)))+w*np.array((2,8,17)),0,255).astype(np.uint8)
def sway(t):return 1.6*math.sin(t*2.3)+1.1*math.sin(t*5.1+1),1.3*math.sin(t*3.1+.6)+.9*math.sin(t*7.7)
def phoneq():return np.float32(json.load(open('n_phone.quad.json')))
PQ=phoneq();PC=PQ.mean(0);PTOP=PQ[:,1].min();PSC=(PQ[:,1].max()-PTOP)/PH      # plate pixels per screen pixel
def pshot(scr,t,z,ytop=None,focus=None,n='n_phone',hit=0,bright=1.):      # ytop: glass top edge at this height; focus=(screen x, y, output y)
    sx,sy=sway(t)
    if focus:cx=PC[0]+(focus[0]-PW/2)*PSC;cy=PTOP+focus[1]*PSC+(960-focus[2])/z
    else:cx=PC[0];cy=PTOP+(960-ytop)/z
    o,mm=shot(n,scr,z,cx+sx/z,cy+(sy+hit*5)/z,1.02,.08,pm2,bright);o=np.clip(o*(1-.55*np.clip((vy-1380)/420,0,1)[...,None]*(1-mm)),0,255);return passing(o,mm,t)
# ---- the advert at the stop
def advert():
    w,h=1200,1800;top,mid=np.array((255,176,92)),np.array((255,104,88));yy=np.linspace(0,1,h)[:,None,None];a=(top*(1-yy)+mid*yy)*np.ones((h,w,3));i=Image.fromarray(a.astype(np.uint8));d=ImageDraw.Draw(i);d.ellipse((330,690,870,1230),fill=(255,226,150))
    for y0,am,c in((1130,60,(214,72,92)),(1260,46,(150,46,92)),(1400,34,(74,28,74))):d.polygon([(0,h)]+[(x,y0+am*math.sin(x/170.+y0)+am*.5*math.sin(x/71.+y0)) for x in range(0,w+8,8)]+[(w,h)],fill=c)
    d.text((600,190),'booking-app',font=F(HF,150,760),fill=(255,255,255),anchor='mm');d.text((600,410),'Your trip. Your card.',font=F(HF,96,620),fill=(92,24,48),anchor='mm');d.text((600,535),'Safe with us.',font=F(HF,128,760),fill=(92,24,48),anchor='mm');d.text((600,1650),'booking-app.example',font=F(HF,68,560),fill=(255,232,214),anchor='mm')
    return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
ADV=advert()
# ---- mail on the maker's laptop
def mail(t):
    w,h=1728,1080;i=Image.new('RGB',(w,h),(246,247,249));d=ImageDraw.Draw(i);d.rectangle((0,0,400,h),fill=(232,235,240));d.text((44,70),'Inbox',font=F(HF,54,680),fill=(24,28,36),anchor='lm')
    for k in range(6):
        y=140+k*150
        if k==0:d.rounded_rectangle((20,y,380,y+130),18,fill=(70,132,250))
        d.rounded_rectangle((44,y+32,44+(230,180,250,200,160,220)[k],y+52),8,fill=(255,255,255) if k==0 else (176,184,196));d.rounded_rectangle((44,y+76,44+(290,300,240,280,300,260)[k],y+90),7,fill=(190,212,255) if k==0 else (204,210,219))
    d.text((470,110),'Your passwords are online',font=F(HF,82,700),fill=(20,24,32),anchor='lm');d.ellipse((470,176,548,254),fill=(240,176,30));d.text((572,215),'a stranger, 23:52',font=F(HF,44,520),fill=(98,106,120),anchor='lm');d.line((470,292,1670,292),fill=(218,223,230),width=3)
    for k,l in enumerate(MSG):d.text((470,390+k*112),l,font=F(HF,72,520),fill=(30,34,42),anchor='lm')
    d.rounded_rectangle((470,760,720,856),24,fill=(70,132,250));d.text((595,808),'Reply',font=F(HF,46,620),fill=(255,255,255),anchor='mm');return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
MAIL=mail(0)
def em(n):
    if n not in MON:MON[n]=cv2.cvtColor(np.array(Image.open(f'e_{n}_mon.png').convert('RGB')),cv2.COLOR_RGB2BGR)
    return MON[n]
def et(n):return tall('e_'+n)
wq=np.float32(json.load(open('w_side.quad.json'))).mean(0)
def laptop(scr,z,dx,dy,gain=1.2):return shot('w_side',scr,z,wq[0]+dx,wq[1]+dy,gain,.08)[0]
BL={}
def face_grade(o,k):return np.clip(o*(k*(1-.38*np.clip((vy-1180)/420,0,1)))[...,None],0,255).astype(np.uint8)
def blink(n,t,ts):      # real lid positions, never a cross-fade: half, shut, shut, half
    k=next((('h','b','b','h','h')[int(round((t-a)*FPS))] for a in ts if 0<=round((t-a)*FPS)<5),None);im=g(n)[0]
    if k is None or not os.path.exists(n+k+'.png'):return im
    if (n,k) not in BL:
        b_=cv2.imread(n+k+'.png');x0,y0,x1,y1=[int(v*q) for v,q in zip(json.load(open(n+k+'.box.json')),(BW,BH,BW,BH))];x0=max(x0,0);x1=min(x1,BW);m=np.zeros((BH,BW),np.float32);m[y0+14:y1-14,x0+14:x1-14]=1;m=cv2.GaussianBlur(m,(0,0),5)[...,None];BL[(n,k)]=(im*(1-m)+b_*m).astype(np.uint8)
    return BL[(n,k)]
FBF=62/36*BH;FW=42/36*BH;FST=40/36*BH
RM={}
def rainmask():
    if 'm' not in RM:z=np.load('zz_n_stop.npy');RM['m']=cv2.resize(cv2.GaussianBlur((z>1.9).astype(np.float32),(0,0),5),(W,H))
    return RM['m']
def hitf(t,ts):return sum(math.exp(-(t-a)*16) for a in ts if 0<=t-a<.4)
K1=[.12+.34*j for j in range(5)];K5=[28.35+.24*j for j in range(5)]
def frame(i):
    t=i/FPS
    if t<3.05:      # five keys, five footsteps
        q=ss(1.55,2.35,t);s=browser(t,'23:41','films.example',.12,.34,1.98,2.38,'404');z=1.44+.04*min(t,1.6)-(1.504-1.10)*q;h_=hitf(t,K1)
        if q<=0:o=pshot(s,t,z,focus=(380,173,300),hit=h_)
        else:A=(PTOP+173*PSC+(960-300)/z)*(1-q)+(PTOP+(960-118)/z)*q;sx,sy=sway(t);o,mm=shot('n_phone',s,z,PC[0]+sx/z,A+sy/z,1.02,.08,pm2);o=np.clip(o*(1-.55*np.clip((vy-1380)/420,0,1)[...,None]*(1-mm)),0,255);o=passing(o,mm,t)
        o=finish(o,i,.10)
    elif t<6.3:
        im,iv=g('n_wide');p=(t-3.05)/3.25;sx,sy=sway(t);o=warp(im,iv,FW,dx=.012-.024*p,dy=0,dz=.01+.05*p,zoom=1.03+.10*p,breath=.6*math.sin(t*1.7),br=1/2.3,pan=sx);o=tint(o,1.14);o=passing(o,None,t,.6);o=finish(o,i,.12)
    elif t<8.2:
        k=min(2,int((t-6.3)/.633));a=6.3+k*.633;s=browser(t,'23:4%d'%(3+k),('recipes.example','sneakers.example','concerts.example')[k],a+.02,.035,a+.22,a+.30,'404');o=pshot(s,t,1.12+.03*(t-6.3),118,hit=hitf(t,[a+.30]));o=finish(o,i,.10)
    elif t<10.95:
        p=(t-8.2)/2.75;s=browser(t,'23:47','booking-app.example',8.35,.11,8.98,9.5,'env');k=ss(9.5,10.95,t);o=pshot(s,t,1.10+.03*p+.22*k,118-30*k);o=tint(o,1+.35*math.exp(-(t-9.5)*7)*(t>=9.5));o=(o*(1-.55*np.clip((vy-1330)/110,0,1))[...,None]).astype(np.uint8) if t>=9.5 else o;o=finish(o,i,.09)
    elif t<14.2:
        iv=g('n_cold')[1];im=blink('n_cold',t,(12.35,13.75));p=(t-10.95)/3.25;sx,sy=sway(t);o=warp(im,iv,FBF,dx=-.004+.008*p,dy=0,dz=.004+.012*p,zoom=1.02+.09*p,breath=1.2*math.sin(t*2.),br=1/.74,pan=sx*.8);o=face_grade(o,1.20);o=passing(o,None,t,.45);o=finish(o,i,.08)
    elif t<17.3:
        p=(t-14.2)/3.1;zq=1.03+.10*p+.14*ss(15.4,17.3,t);sx,sy=sway(t*.5);q=np.float32(json.load(open('n_stop.quad.json'))).mean(0);e=ss(15.2,17.3,t);o,mm=shot('n_stop',ADV,zq,BW/2+(q[0]-BW/2)*(.12+.55*e)+sx-10+20*p,BH/2+(q[1]+130-BH/2)*.5*e+sy,.90,.10,None,1.14)
        o=addl(o,(rain((H,W),t,420,70,2100,120,.05,3)*rainmask()).astype(np.uint8),(.55,.5,.45));o=finish(o,i,.14)
    elif t<19.25:
        o=pshot(note(t,17.4,18.95),t,1.10+.05*(t-17.3)/1.95,118,hit=hitf(t,[18.95]));o=finish(o,i,.10)
    elif t<21.05:
        p=(t-19.25)/1.8;o=laptop(MAIL,1.52+.12*p,20,-60,.90);o=tint(o,1.05);o=finish(o,i,.07)
    elif t<21.95:
        p=(t-21.05)/.9;o=laptop(turn(em('scan_run'),*SPM,t),1.30+.06*p,30,0);o=finish(o,i,.12)
    elif t<24.5:
        q=ss(22.45,23.2,t);p=(t-21.95)/2.55;k=math.exp(-(t-21.95)*7);ky=ss(23.2,23.4,t);a=et('scan_bad')
        if ky>0:
            a=a.copy();c=tuple(int(v*ky) for v in(70,84,255));cv2.rectangle(a,(806,774),(1186,896),c,4,cv2.LINE_AA);cv2.rectangle(a,(58,1150),(352,1220),c,4,cv2.LINE_AA)
        o=macro(a,430+(612-430)*q,600+(1090-600)*q+14*p,1.28+.02*p+.10*k-.415*q+.02*ss(23.2,24.5,t),t,(8,10,26),.44,.05-.028*q);o=tint(o,1+.5*k);o=cv2.multiply(o,DK,scale=1/255.) if q>.5 else o;o=finish(o,i,.24)
    elif t<26.6:
        p=(t-24.5)/2.1;a=et('scan_bad')
        if t>25.2:a=a.copy();cv2.rectangle(a,(932,1445),(1131,1511),(61,255,200),4,cv2.LINE_AA)
        o=macro(a,612,1610+14*p,.90+.03*p,t,(6,18,12),.44,.022);o=cv2.multiply(o,DK,scale=1/255.);o=finish(o,i,.2)
    elif t<28.0:
        p=(t-26.6)/1.4;k=ss(26.86,26.96,t);s=turn(em('scan_run'),*SPM,t) if k<1 else None;s=em('scan_ok') if k==1 else mixw(s,em('scan_ok'),k);e=ss(26.8,27.8,t);o=laptop(s,1.34+.04*p+.40*e,20-70*e,-10-60*e)
        if k>0:o=np.clip(o+np.array((6,26,16),np.float32)*(k*(.45+.5*math.exp(-(t-26.9)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.12)
    elif t<31.05:
        q=ss(29.35,30.05,t);s=browser(t,'23:41','booking-app.example',28.35,.24,29.62,30.1,'404');z=1.44-.34*q+.01*(t-28)
        if q<=0:o=pshot(s,t+9,z,focus=(380,173,300),hit=hitf(t,K5))
        else:A=(PTOP+173*PSC+(960-300)/z)*(1-q)+(PTOP+(960-118)/z)*q;sx,sy=sway(t+9);o,mm=shot('n_phone',s,z,PC[0]+sx/z,A+sy/z,1.02,.08,pm2);o=np.clip(o*(1-.55*np.clip((vy-1380)/420,0,1)[...,None]*(1-mm)),0,255);o=passing(o,mm,t+9)
        o=finish(o,i,.10)
    elif t<32.75:
        iv=g('n_grin')[1];im=blink('n_grin',t,(31.75,));p=(t-31.05)/1.7;sx,sy=sway(t);o=warp(im,iv,FBF,dx=.004-.008*p,dy=0,dz=.010-.006*p,zoom=1.07-.03*p,breath=1.2*math.sin(t*1.8),br=1/.74,pan=sx*.8);o=face_grade(o,1.16);o=passing(o,None,t,.45);o=finish(o,i,.08)
    else:
        u=t-32.75;pi=Image.new('RGB',(W,H),(4,4,5));d=ImageDraw.Draw(pi);mx=lambda c,a:tuple(int(4+(v-4)*a) for v in c);f=F(HF,86,640)
        for k,(s,a) in enumerate((('Hope for the',.15),('kind stranger.',.15),('Don’t plan on one.',1.55))):
            q=ss(a,a+.4,u);d.text((W/2,650+k*110+(36 if k>1 else 0)+(1-q)*18),s,font=f,fill=mx((243,246,244),q),anchor='mm')
        q=ss(2.5,3.0,u)
        if q>0:
            w=F(HF,60,700);n=F(HF,60,400);tw=w.getlength('NEURAVON ')+n.getlength('Scan');x=W/2-(tw+92)/2;d.rounded_rectangle((x,1130,x+68,1198),17,fill=mx((200,255,61),q));cx,cy=x+34,1166;c=mx((11,13,2),q)
            d.arc((cx-22,cy-22,cx+22,cy+22),180,360,fill=c,width=7);d.arc((cx-11,cy-11,cx+11,cy+11),180,360,fill=c,width=6);d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c);d.line((cx,cy,cx+13,cy+16),fill=c,width=7)
            d.text((x+92,1165),'NEURAVON',font=w,fill=mx((243,246,244),q),anchor='lm');d.text((x+92+w.getlength('NEURAVON '),1165),'Scan',font=n,fill=mx((163,171,179),q),anchor='lm');d.text((W/2,1270),'neuravon-scan.vercel.app',font=F(HM,40,450),fill=mx((200,255,61),q),anchor='mm')
        o=finish(cv2.cvtColor(np.array(pi),cv2.COLOR_RGB2BGR),i,.35)
        if t>36.75:o=tint(o,1-ss(36.75,37.35,t))
    return sub(o,t)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(x) for x in sys.argv[2:]];im=[cv2.resize(frame(int(x*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in ts];k=5;rows=[np.hstack((im[a:a+k]+[np.zeros_like(im[0])]*k)[:k]) for a in range(0,len(im),k)];cv2.imwrite('sheet.jpg',np.vstack(rows))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-g','24','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
