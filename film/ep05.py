# Film 05 "Ten Minutes to Six": a freelancer checks his first big project before he presses send. Picture.
from ep04 import *
import ep01 as E1
TOTAL=37.6
SUB=[(.35,2.75,'Ten minutes to six.|The client is calling.'),(3.15,5.15,'My first big project.|It’s done.'),(5.8,7.2,'I just have to press send.'),(7.95,9.1,'But if something leaks,'),(9.4,10.9,'it leaks with|my name on it.'),(11.1,12.3,'So I check it first.'),(14.0,14.8,'Thirty-nine.'),(15.1,17.85,'Her customers. Their addresses.|Open to anyone.'),(18.45,20.1,'Three problems.|Seven minutes.'),(20.35,20.9,'One.'),(21.8,22.4,'Two.'),(23.25,23.85,'Three.'),(25.1,25.75,'Come on.'),(27.35,27.95,'Send.'),(30.7,31.6,'She’ll never know.'),(32.5,33.15,'I will.')]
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
# ---- clock hands, drawn on the dial; the clock shows the time of the story
def handpic(mn,sec):
    S_=1400;c=S_/2;L=Image.new('L',(S_,S_),0);R=Image.new('L',(S_,S_),0);d=ImageDraw.Draw(L);e=ImageDraw.Draw(R);h=(17+mn/60.)%12
    def hand(dr,a,l,b,w0,w1):
        s,k=math.sin(a),-math.cos(a);p=lambda r,w:(c+s*r-k*w,c+k*r+s*w);dr.polygon([p(-b,-w0),p(l,-w1),p(l,w1),p(-b,w0)],fill=255)
    hand(d,h*math.pi/6,.50*c,.10*c,17,13);hand(d,mn*math.pi/30,.76*c,.11*c,12,8);d.ellipse((c-30,c-30,c+30,c+30),fill=255);hand(e,sec*math.pi/30,.80*c,.20*c,4.5,3);e.ellipse((c-19,c-19,c+19,c+19),fill=255);return np.array(L),np.array(R)
def sechand(t):      # jumps each second with a small bounce
    n=math.floor(t);u=t-n;return n-1+min(1,u/.06)+(.16*math.exp(-(u-.06)*22)*math.cos((u-.06)*60) if u>.06 else 0)
def hands_on(im,n,mn,sec):
    q=np.float32(json.load(open(n+'.clock.json')));L,R=handpic(mn,sec);S_=L.shape[0];M=cv2.getPerspectiveTransform(np.float32([[0,0],[S_,0],[S_,S_],[0,S_]]),np.float32([q[3],q[2],q[1],q[0]]));w=np.linalg.norm(q[1]-q[0]);k=max(1,int(S_/w/2)*2+1)
    if k>1:L=cv2.GaussianBlur(L,(k,k),0);R=cv2.GaussianBlur(R,(k,k),0)
    f=lambda a,o=(0,0):cv2.warpPerspective(a,np.float32([[1,0,o[0]],[0,1,o[1]],[0,0,1]])@M,(BW,BH),flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255.
    o=im.astype(np.float32);sh=f(np.maximum(L,R),(w*.014,w*.016));sh=cv2.GaussianBlur(sh,(0,0),max(.6,w*.006))[...,None] if sh.ndim==3 else sh;o*=1-.5*np.clip(sh,0,1);a=f(L);o=o*(1-a)+np.array((20,17,16))*a;a=f(R);return np.clip(o*(1-a)+np.array((28,62,214))*a,0,255).astype(np.uint8)
def clockshot(mn,sec,z,dx=0,dy=0):
    im=hands_on(g('o_clock')[0],'o_clock',mn,sec);k=1/z;return cv2.warpAffine(im,np.float32([[z,0,W/2-(BW/2+dx)*z],[0,z,H/2-(BH/2+dy)*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
# ---- phone
def status(q,clock):q.t((54,34),clock,FF(HF,38,600),(240,243,248));q.rr((640,42,700,70),9,outline=(200,205,215),width=3);q.rr((646,48,682,64),4,fill=(200,205,215))
def ring(t):
    q=Dr((19,27,36));status(q,'17:50');cx,cy=380,500;b=.5+.5*math.sin(t*7)
    for r,a in((250+16*b,30),(205+10*b,44)):q.el((cx-r,cy-r,cx+r,cy+r),(19+a//3,27+a//2,36+a))
    q.el((cx-158,cy-158,cx+158,cy+158),(214,112,62));q.t((cx,cy+4),'N',FF(HF,170,620),(255,244,232),'mm');q.t((cx,850),'Nora',FF(HF,118,680),(246,248,251),'mm');q.t((cx,960),'Client',FF(HF,62,520),(255,178,110),'mm');q.t((cx,1046),'calling'+'.'*(1+int(t*2.5)%3),FF(HF,48,460),(158,170,188),'mm')
    for x,c,an in((190,(226,58,52),135),(570,(48,186,96),0)):
        r=92+(7*b if x>300 else 0);y=1330;q.el((x-r,y-r,x+r,y+r),c);l=Image.new('L',(400,400),0);dd=ImageDraw.Draw(l);dd.arc((70,110,330,370),200,340,fill=255,width=54);dd.rounded_rectangle((58,176,134,256),20,fill=255);dd.rounded_rectangle((266,176,342,256),20,fill=255);l=l.rotate({135:0,0:125}[an],resample=Image.BICUBIC,center=(200,215)).resize((230,230));q.i.paste((255,255,255),(int(x*S2-115),int(y*S2-122)),l)
    return q.bgr()
def note5(clock,t,a,txt,missed=False):      # lock screen with one big message
    q=Dr((17,24,33));status(q,'');q.t((380,190),clock,FF(HF,190,560),(248,249,252),'mm');q.t((380,320),'Friday, 18 December',FF(HF,44,480),(170,182,200),'mm');k=ss(a,a+.2,t);f=FF(HF,70,560);ls=[]
    for p in txt.split('|'):ls+=wrapt(f,p,600*S2)
    if k>0:
        y=430+(1-k)*60;h=190+len(ls)*88;m=lambda c:tuple(int(17+(v-17)*k) for v in c);q.rr((30,y,730,y+h),44,fill=m((240,243,247)));q.el((62,y+38,142,y+118),m((214,112,62)));q.t((102,y+79),'N',FF(HF,46,640),m((255,244,232)),'mm');q.t((166,y+78),'Nora',FF(HF,50,660),m((28,33,42)),'lm');q.t((694,y+78),'now',FF(HF,38,460),m((120,128,142)),'rm')
        for j,l in enumerate(ls):q.t((64,y+182+j*88),l,f,m((18,22,30)),'lm')
        if missed:y2=y+h+22;q.rr((30,y2,730,y2+116),38,fill=m((62,72,88)));q.t((64,y2+58),'2 missed calls',FF(HF,46,560),m((255,138,120)),'lm');q.t((694,y2+58),'Nora',FF(HF,40,480),m((190,200,214)),'rm')
    return q.bgr()
OQ=np.float32(json.load(open('o_phone.quad.json')));OC=OQ.mean(0)
def buzzx(t,ts):return sum(math.sin(t*300)*(a<t<a+.40) for a in ts)
def ph5(scr,t,z,dx=0,dy=0,bz=0,gain=1.02):
    o,mm=shot('o_phone',scr,z,OC[0]+dx+bz*1.8,OC[1]+205+dy+bz*.8,gain,.08,pm2);gl=scr[::40,::40].mean((0,1));w=np.exp(-(((vx-W/2)/620)**2+((vy-820)/760)**2))[...,None]*(1-mm);return np.clip(o+w*gl*.10,0,255).astype(np.uint8)
# ---- the mail with the hand-over
MB=(110,1180,470,1312)
def mail5(sent=0,down=False):
    w,h=1216,2100;i=Image.new('RGB',(w,h),(12,14,18));d=ImageDraw.Draw(i);tx=lambda x,y,s,z,wt,c:d.text((x,y),s,font=F(HF,z,wt),fill=c,anchor='lm');d.rounded_rectangle((60,250,1156,1390),34,fill=(27,31,39));tx(110,330,'New message',44,560,(150,160,176))
    for y in(400,520,650):d.line((60,y,1156,y),fill=(46,52,63),width=2)
    tx(110,460,'To',44,460,(128,138,154));tx(210,460,'Nora (client)',50,560,(228,233,240));tx(110,586,'final_FINAL',68,700,(248,250,252));tx(110,750,'Hi Nora,',54,480,(222,228,236));tx(110,840,'the booking app is ready.',54,480,(222,228,236));tx(110,930,'Everything you need is attached.',54,480,(222,228,236))
    d.rounded_rectangle((110,1010,740,1110),22,fill=(43,50,62));d.rounded_rectangle((134,1032,190,1088),12,fill=(214,112,62));tx(214,1060,'handover_final_FINAL.zip',40,540,(222,228,236))
    c=(38,92,214) if down else (62,126,255)
    if sent:c=(200,255,61)
    d.rounded_rectangle(MB,30,fill=c);d.text(((MB[0]+MB[2])/2,(MB[1]+MB[3])/2),'Sent' if sent else 'Send',font=F(HF,64,680),fill=(14,18,4) if sent else (255,255,255),anchor='mm')
    if sent:tx(510,1246,'17:59',56,560,(200,255,61))
    return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
MM={k:mail5(*v) for k,v in dict(a=(0,),d=(0,True),s=(1,)).items()}
def cursor(a,x,y,s=1.7):
    p=np.array([(0,0),(0,44),(10,35),(17,51),(25,47),(18,32),(31,31)],float)*s+np.array((x,y));p=(p*16).astype(np.int32);cv2.fillPoly(a,[p],(250,250,250),cv2.LINE_AA,4);cv2.polylines(a,[p],True,(15,15,18),4,cv2.LINE_AA,4);return a
def hm(n):
    if n not in MON:MON[n]=cv2.cvtColor(np.array(Image.open(f'h_{n}_mon.png').convert('RGB')),cv2.COLOR_RGB2BGR)
    return MON[n]
def ht(n):return tall('h_'+n)
CB=((933,1479),(933,2400),(933,3250));TITLE=(1184,2105,2955)
SQ=np.float32(json.load(open('o_side.quad.json'))).mean(0)
def lap(scr,z,dx,dy,gain=1.15):return shot('o_side',scr,z,SQ[0]+dx,SQ[1]+dy,gain,.08)[0]
FW5=40/36*BH;FF5=62/36*BH
def fix(k,t,t0):      # one finding, its fix prompt, one click
    u=t-t0;a=ht('scan_bad').copy();x,y=CB[k];cl=u>.38
    if cl:cv2.rectangle(a,(x,y),(x+197,y+63),(61,255,200),5,cv2.LINE_AA)
    q=ss(0,.30,u);cursor(a,x+260-150*q,y+230-195*q);s=1-ss(0,.22,u);o=macro(a,612,y-40-330*s+10*u,.90+.03*u-(.012 if .38<u<.46 else 0),t,(6,18,12),.44,.022)
    if s>.02:n=int(2+44*s)|1;o=cv2.blur(o,(1,n))
    o=cv2.multiply(o,DK,scale=1/255.);return tint(o,1+.25*math.exp(-(u-.38)*9)*(cl))
BAR=1-np.clip((vy-1330)/90,0,1)*.55
def shade(o,k=1.):return np.clip(o*(k*BAR)[...,None],0,255).astype(np.uint8)
def frame(i):
    t=i/FPS
    if t<2.95:
        on=0 if t<.08 else 1;s=ring(t) if on else np.zeros((PH*S2,PW*S2,3),np.uint8)+6;p=t/2.95;o=ph5(s,t,1.02+.10*p,0,-8*p,buzzx(t,(.08,.62,1.55,2.09)));o=tint(o,1.12 if on else .7);o=finish(o,i,.10)
    elif t<5.5:
        iv=g('o_wide')[1];im=hands_on(g('o_wide')[0],'o_wide',50.2,sechand(t+10));p=(t-2.95)/2.55;o=warp(im,iv,FW5,dx=.022-.044*p,dy=0,dz=.02+.10*p,zoom=1.02+.05*p,breath=1.0*math.sin(t*1.8),br=1/2.1);o=shade(o,1.12);o=finish(o,i,.12)
    elif t<7.6:
        p=(t-5.5)/2.1;q=ss(5.6,6.7,t);a=MM['a'].copy();x=900-(900-330)*q;y=1700-(1700-1262)*q+(4*math.sin(t*5) if q>=1 else 0);cursor(a,x,y,2.);z=ss(6.2,7.6,t);o=macro(a,600-70*z,860+190*z,.92+.17*z,t,(16,12,6),.46,.035);o=cv2.multiply(o,DK,scale=1/255.);o=finish(o,i,.12)
    elif t<11.0:
        iv=g('o_cold')[1];im=blink('o_cold',t,(8.5,10.55));p=(t-7.6)/3.4;o=warp(im,iv,FF5,dx=-.005+.010*p,dy=0,dz=.004+.018*p,zoom=1.02+.09*p,breath=1.1*math.sin(t*1.9),br=1/.80);o=shade(o,1.10);o=finish(o,i,.09)
    elif t<12.65:
        p=(t-11)/1.65;o=clockshot(51.9+.1*p,sechand(t),1.02+.05*p,10,-20);o=shade(o,1.08);o=finish(o,i,.10)
    elif t<13.75:
        p=(t-12.65)/1.1;o=lap(turn(hm('scan_run'),*SPM,t),1.26+.08*p,-30,60);o=tint(o,1.1);o=finish(o,i,.12)
    elif t<18.05:
        q=ss(14.85,15.65,t);p=(t-13.75)/4.3;k=math.exp(-(t-13.75)*7);ky=ss(16.3,16.5,t);a=ht('scan_bad')
        if ky>0:a=a.copy();cv2.rectangle(a,(66,1383),(1150,1431),tuple(int(v*ky) for v in(70,84,255)),4,cv2.LINE_AA)
        o=macro(a,430+(612-430)*q,600+(1330-600)*q+14*p,1.28+.02*p+.10*k-.375*q+.03*ss(15.7,18,t),t,(8,14,28),.44,.05-.028*q);o=tint(o,1+.5*k);o=cv2.multiply(o,DK,scale=1/255.) if q>.5 else o;o=finish(o,i,.24)
    elif t<20.25:
        p=(t-18.05)/2.2;o=ph5(note5('17:53',t,18.12,'I’m walking into the meeting.|Is it ready?',True),t,1.03+.06*p,0,0,buzzx(t,(18.12,)));o=tint(o,1.12);o=finish(o,i,.10)
    elif t<24.6:
        k=min(2,int((t-20.25)/1.45));a=20.25+1.45*k;u=t-a
        if u<.88:o=fix(k,t,a);o=finish(o,i,.2)
        else:
            m0=(53.2,55.0,56.6)[k];m1=(55.0,56.6,57.9)[k];q=ss(.88,1.36,u);mn=m0+(m1-m0)*q;o=clockshot(mn,(mn*60+7*t)%60,1.30+.10*(u-.88)+.05*k,30,-10);o=shade(o,1.08);o=finish(o,i,.10)
    elif t<27.0:
        p=(t-24.6)/2.4;k=ss(26.0,26.1,t);s=turn(hm('scan_run2'),*SPM,t) if k<1 else None;s=hm('scan_ok') if k==1 else mixw(s,hm('scan_ok'),k);e=ss(25.95,26.9,t);o=lap(s,1.28+.05*p+.46*e,-20-80*e,50-60*e)
        if k>0:o=np.clip(o+np.array((6,26,16),np.float32)*(k*(.45+.6*math.exp(-(t-26.03)*4)))*GLW,0,255).astype(np.uint8)
        o=tint(o,1.08);o=finish(o,i,.12)
    elif t<28.5:
        u=t-27.0;c=27.72;a=(MM['a'] if t<c else MM['d'] if t<c+.10 else MM['s']).copy();q=ss(27.05,27.5,t);cursor(a,420-90*q,1390-120*q,2.);o=macro(a,540,1090,1.05+.05*u-(.015 if c<t<c+.1 else 0),t,(16,12,6) if t<c+.1 else (8,30,20),.46,.035);o=cv2.multiply(o,DK,scale=1/255.);o=tint(o,1+.35*math.exp(-(t-c-.1)*7)*(t>c+.1));o=finish(o,i,.14)
    elif t<29.95:
        p=(t-28.5)/1.45;sec=57+(t-28.5)*2.1;o=clockshot(59.95+.05*min(1,(t-28.5)/1.43),58+sechand(1+(t-28.5)*1.45),1.12+.06*p,20,-20);o=shade(o,1.10);o=finish(o,i,.10)
    elif t<32.0:
        p=(t-29.95)/2.05;o=ph5(note5('18:01',t,30.05,'It’s perfect.|Thank you!'),t,1.03+.08*p,0,0,buzzx(t,(30.05,))*.8);o=tint(o,1.14);o=finish(o,i,.10)
    elif t<33.75:
        iv=g('o_smile')[1];im=blink('o_smile',t,(33.1,));p=(t-32.0)/1.75;o=warp(im,iv,FF5,dx=.004-.008*p,dy=0,dz=.012-.006*p,zoom=1.07-.03*p,breath=1.3*math.sin(t*1.7),br=1/.80);o=shade(o,1.12);o=finish(o,i,.09)
    else:
        u=t-33.75;pi=Image.new('RGB',(W,H),(4,4,5));d=ImageDraw.Draw(pi);mx=lambda c,a:tuple(int(4+(v-4)*a) for v in c);f=F(HF,86,640)
        for k,(s,a) in enumerate((('The best work',.15),('is the problem',.75),('they never see.',1.35))):
            q=ss(a,a+.4,u);d.text((W/2,660+k*112+(1-q)*18),s,font=f,fill=mx((243,246,244),q),anchor='mm')
        q=ss(2.4,2.9,u)
        if q>0:
            w=F(HF,60,700);n=F(HF,60,400);tw=w.getlength('NEURAVON ')+n.getlength('Scan');x=W/2-(tw+92)/2;d.rounded_rectangle((x,1130,x+68,1198),17,fill=mx((200,255,61),q));cx,cy=x+34,1166;c=mx((11,13,2),q)
            d.arc((cx-22,cy-22,cx+22,cy+22),180,360,fill=c,width=7);d.arc((cx-11,cy-11,cx+11,cy+11),180,360,fill=c,width=6);d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c);d.line((cx,cy,cx+13,cy+16),fill=c,width=7)
            d.text((x+92,1165),'NEURAVON',font=w,fill=mx((243,246,244),q),anchor='lm');d.text((x+92+w.getlength('NEURAVON '),1165),'Scan',font=n,fill=mx((163,171,179),q),anchor='lm');d.text((W/2,1270),'neuravon-scan.vercel.app',font=F(HM,40,450),fill=mx((200,255,61),q),anchor='mm')
        o=finish(cv2.cvtColor(np.array(pi),cv2.COLOR_RGB2BGR),i,.35)
        if t>37.05:o=tint(o,1-ss(37.05,37.58,t))
    return sub(o,t)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(x) for x in sys.argv[2:]];im=[cv2.resize(frame(int(x*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in ts];k=6;rows=[np.hstack((im[a:a+k]+[np.zeros_like(im[0])]*k)[:k]) for a in range(0,len(im),k)];cv2.imwrite('sheet.jpg',np.vstack(rows))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-g','24','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
