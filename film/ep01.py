import cv2,numpy as np,subprocess,sys,os,math
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS=1080,1920,24;BW,BH=1152,2048;HF=os.path.expanduser('~/.fonts/geist-latin-wght-normal.ttf');HM=os.path.expanduser('~/.fonts/geist-mono-latin-wght-normal.ttf')
def F(p,s,w):f=ImageFont.truetype(p,s);f.set_variation_by_axes([w]);return f
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
DP={'v_side2':'v_side1','v_dawn':'v_back','v_phoned':'v_phone'}
import json
def load(n):
    im=cv2.imread(n+'.png');zf='zz_'+DP.get(n,n)+'.npy';z=np.load(zf).astype(np.float32) if os.path.exists(zf) else np.full((BH,BW),2.,np.float32);inv=1/np.minimum(z,150);inv=cv2.resize(cv2.dilate(inv,np.ones((7,7))),(BW//2,BH//2),interpolation=cv2.INTER_AREA);inv=cv2.GaussianBlur(inv,(0,0),1.6)
    return im,(inv,cv2.dilate(inv,np.ones((13,13))))
QX=(np.linspace(-W/2,W/2,W//2,dtype=np.float32)[None]).repeat(H//2,0);QY=(np.linspace(-H/2,H/2,H//2,dtype=np.float32)[:,None]).repeat(W//2,1)
def warp(im,iv,fpx,dx=0,dy=0,dz=0,zoom=1.,breath=0,br=None,pan=0):
    # output pixel -> base pixel. Depth is read at the source point, found by iterating, so edges stay straight
    X=QX/zoom;Y=QY/zoom;inv,far=iv;S=lambda m,x,y:cv2.remap(m,(x+BW/2)/2-.25,(y+BH/2)/2-.25,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    iz=S(far,X,Y)
    for _ in range(5):
        k=1-dz*iz;mx=X*k+dx*fpx*iz;my=Y*k+dy*fpx*iz;iz=.35*iz+.65*S(inv,mx,my)
    k=1-dz*iz;mx=X*k+dx*fpx*iz;my=Y*k+dy*fpx*iz
    if breath:my=my+breath*np.exp(-((iz-br)/(.16*br))**2)
    mx=cv2.resize(mx+pan+BW/2,(W,H),interpolation=cv2.INTER_LINEAR);my=cv2.resize(my+BH/2,(W,H),interpolation=cv2.INTER_LINEAR);return cv2.remap(im,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def lin(im):return im
rg=np.random.default_rng(5)
def rain(shape,t,n,L,sp,al,ang=.06,seed=1,th=1):
    h,w=shape;c=np.zeros((h//2,w//2),np.uint8);q=np.random.default_rng(seed);x=q.random(n)*w*1.2-.1*w;y0=q.random(n)*(h+400);v=sp*(.75+.5*q.random(n));b=q.random(n)
    for i in range(n):
        y=(y0[i]+v[i]*t)%(h+400)-200;l=L*(.6+.8*b[i]);cv2.line(c,(int(x[i]+ang*y)//2,int(y)//2),(int(x[i]+ang*(y-l))//2,int(y-l)//2),int(al*(.35+.65*b[i])),th,cv2.LINE_AA)
    return cv2.resize(cv2.GaussianBlur(c,(3,3),0),(w,h))
def addl(im,m,col):  # additive single layer
    return cv2.add(im,cv2.merge([cv2.convertScaleAbs(m,alpha=c) for c in col]))
nz=[cv2.GaussianBlur(np.tile(rg.normal(size=(512,256)).astype(np.float32),(3,3)),(0,0),s)[512:1024,256:512].copy() for s in(22,9)];nz=[(n-n.min())/(n.max()-n.min()) for n in nz]
def steam(t,w,h):
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u=yy/h
    wx=xx+26*np.sin(yy/70+t*1.1)*(1-u)+16*np.sin(yy/31-t*1.7)*(1-u)
    a=cv2.remap(nz[0],np.mod(wx*.55,255),np.mod(yy*.5+t*62,511),cv2.INTER_LINEAR);b=cv2.remap(nz[1],np.mod(wx*.7+40,255),np.mod(yy*.6+t*95,511),cv2.INTER_LINEAR)
    c=(wx-w/2)/(w*(.13+.22*(1-u)));m=np.exp(-c*c*1.4)*np.clip((1-u)*0+u*2.2,0,1)*np.clip((1-u)*9,0,1);return np.clip((a*.65+b*.5-.5)*3.2,0,1)*m
grain=[np.clip(cv2.GaussianBlur(rg.normal(128,17,(H//1,W)).astype(np.float32),(0,0),.7)*1.0,0,255).astype(np.uint8) for _ in range(7)]
vy,vx=np.mgrid[0:H,0:W].astype(np.float32);vg=1-.42*np.clip((((vx-W/2)/(W*.72))**2+((vy-H/2)/(H*.66))**2),0,1)**1.3;vg=cv2.merge([(vg*255).astype(np.uint8)]*3)
def finish(im,i,bloom=.34):
    s=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA);b=cv2.subtract(s,(105,105,105,0));b=cv2.addWeighted(cv2.GaussianBlur(b,(0,0),7),.6,cv2.GaussianBlur(b,(0,0),26),.9,0);b=cv2.merge([cv2.convertScaleAbs(b[...,k],alpha=a) for k,a in enumerate((.92,.92,1.12))])
    im=cv2.addWeighted(im,1,cv2.resize(b,(W,H)),bloom*2,0);im=cv2.multiply(im,vg,scale=1/255.)
    g=grain[i*3%7];g=np.roll(g,(i*131%H,i*77%W),(0,1));return cv2.addWeighted(im,1,cv2.merge([g]*3),.42,-128*.42)
SUB=[(.3,3.6,'2:47 AM. A stranger texts me.'),(3.85,6.75,'“Why can I see everyone’s emails in your app?”'),(7.15,8.8,'I launched it yesterday.'),(9.2,12.65,'The AI wrote the code.|It worked. So I shipped it.'),(12.85,14.9,'Nobody checked it.|Not even me.'),(15.2,16.5,'So I scan it.'),(16.95,18.3,'Four out of a hundred.'),(18.65,21.5,'My whole user table. Open to anyone.'),(21.85,23.7,'One prompt. One fix.'),(24.6,25.8,'Scan it again.'),(26.05,27.1,'One hundred.'),(27.5,30.3,'At sunrise, I text him back:|try now.')]
subs=[]
for a,b,s in SUB:
    f=F(HF,58,560);ws=s.split();ls=[''];
    for w in ws:
        if f.getlength(ls[-1]+' '+w)>820:ls.append(w)
        else:ls[-1]=(ls[-1]+' '+w).strip()
    if len(ls)==2 and len(ls[1].split())<2:k=len(ws)//2+1;ls=[' '.join(ws[:k]),' '.join(ws[k:])]
    if '|' in s:ls=s.split('|')
    i=Image.new('L',(W,190),0);d=ImageDraw.Draw(i)
    for k,l in enumerate(ls):d.text((W/2,45+k*72),l,font=f,fill=255,anchor='mm')
    m=np.array(i);subs.append((a,b,m,cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))),(0,0),9)))
def sub(im,t):
    for a,b,m,sh in subs:
        if a-.05<=t<b+.15:
            k=ss(a-.05,a+.12,t)*(1-ss(b,b+.15,t));r=im[1400:1590];x=r.astype(np.float32)*(1-(sh[...,None]/255.)*.72*k);x=x*(1-m[...,None]/255.*k)+np.array((238,244,248))*(m[...,None]/255.*k);im[1400:1590]=x.astype(np.uint8)
    return im
C={}
def g(n):
    if n not in C:C[n]=load(n)
    return C[n]
# ---- phone screen, drawn live and laid onto the rendered glass
def wrapt(f,t,w):
    o=['']
    for q in t.split():
        if f.getlength(o[-1]+' '+q)>w:o.append(q)
        else:o[-1]=(o[-1]+' '+q).strip()
    return o
def phone(msgs,clock,t,on=1.,name='Unknown number'):
    PW,PH=760,1644;i=Image.new('RGB',(PW,PH),(9,11,15));d=ImageDraw.Draw(i);d.text((54,34),clock,font=F(HF,38,600),fill=(240,243,248));d.rounded_rectangle((640,42,700,70),9,outline=(200,205,215),width=3);d.rounded_rectangle((646,48,680,64),4,fill=(200,205,215));d.ellipse((PW/2-52,120,PW/2+52,224),fill=(52,60,76));d.ellipse((PW/2-17,140,PW/2+17,174),fill=(150,160,178));d.pieslice((PW/2-36,180,PW/2+36,252),180,360,fill=(150,160,178));d.rectangle((PW/2-60,217,PW/2+60,256),fill=(9,11,15));d.text((PW/2,262),name,font=F(HF,34,540),fill=(214,220,230),anchor='mm');d.line((0,312,PW,312),fill=(30,35,44),width=2)
    y=372;f=F(HF,58,500)
    for a,me,tx in msgs:
        k=ss(a,a+.18,t)
        if k<=0:continue
        if tx=='...':
            nxt=[m for m in msgs if m[0]>a and m[2]!='...'];
            if nxt and t>=nxt[-1][0]:continue
            d.rounded_rectangle((40,y,190,y+96),46,fill=(38,44,56))
            for q in range(3):d.ellipse((74+q*34,y+38+7*math.sin(t*9-q),94+q*34,y+58+7*math.sin(t*9-q)),fill=(150,158,172))
            y+=130;continue
        l=wrapt(f,tx,470);w=max(f.getlength(q) for q in l)+76;h=len(l)*70+46;x=PW-40-w if me else 40;c=(34,120,84) if me else (38,44,56);d.rounded_rectangle((x,y+(1-k)*40,x+w,y+h+(1-k)*40),44,fill=tuple(int(9+(v-9)*k) for v in c))
        for q,ln in enumerate(l):d.text((x+38,y+20+q*70+(1-k)*40),ln,font=f,fill=tuple(int(30+(v-30)*k) for v in(244,247,250)))
        y+=h+26
    d.rounded_rectangle((36,PH-150,PW-36,PH-66),42,outline=(44,51,63),width=3);d.text((76,PH-108),'Message',font=F(HF,36,430),fill=(100,110,126),anchor='lm');d.rounded_rectangle((PW/2-120,PH-34,PW/2+120,PH-26),4,fill=(190,196,206))
    return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
pm=np.zeros((1644,760),np.uint8);cv2.rectangle(pm,(46,0),(714,1643),255,-1);cv2.rectangle(pm,(0,46),(759,1597),255,-1);[cv2.circle(pm,c,46,255,-1) for c in((46,46),(713,46),(46,1597),(713,1597))]
def glass(n,scr,on,gain=1.):
    im=g(n)[0];q=np.float32(json.load(open(n+'.quad.json')));M=cv2.getPerspectiveTransform(np.float32([[0,0],[760,0],[760,1644],[0,1644]]),np.float32([q[3],q[2],q[1],q[0]]));a=cv2.warpPerspective(scr,M,(BW,BH),flags=cv2.INTER_AREA);m=cv2.warpPerspective(pm,M,(BW,BH),flags=cv2.INTER_AREA)[...,None]/255.;rf=im.astype(np.float32)*(.10 if on>0 else .3);return np.clip(im*(1-m)+(a*on*gain+rf)*m,0,255).astype(np.uint8)
TALL={}
def tall(n):
    if n not in TALL:TALL[n]=cv2.cvtColor(np.array(Image.open(f'../dash/{n}_tall.png').convert('RGB')),cv2.COLOR_RGB2BGR)
    return TALL[n]
def macro(a,cx,cy,sc,t,tint,foc=.5,tilt=.05):
    # the real product page, filmed up close at a slight angle
    h,w=a.shape[:2];X=lambda x,y:((x-cx)*sc,(y-cy)*sc);vw,vh=W/2/sc*1.25,H/2/sc*1.25;src=np.float32([[cx-vw,cy-vh],[cx+vw,cy-vh],[cx+vw,cy+vh],[cx-vw,cy+vh]]);k=1.25;dst=np.float32([[W/2-W/2*k*(1-tilt),H/2-H/2*k*(1-tilt*.4)],[W/2+W/2*k*(1+tilt),H/2-H/2*k*(1+tilt*.9)],[W/2+W/2*k*(1+tilt*.9),H/2+H/2*k*(1+tilt*.7)],[W/2-W/2*k*(1-tilt*.8),H/2+H/2*k*(1-tilt*.6)]])
    im=cv2.warpPerspective(a,cv2.getPerspectiveTransform(src,dst),(W,H),flags=cv2.INTER_CUBIC,borderValue=(10,8,7));im=cv2.convertScaleAbs(im,alpha=1.3)
    b1=cv2.GaussianBlur(im,(0,0),3);b2=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4)),(0,0),3.2),(W,H));q=np.clip(np.abs(vy[:,:1]-H*foc)/(H*.5),0,1)**1.7;w1=np.clip(q*2,0,1)[...,None];w2=np.clip(q*2-1,0,1)[...,None];o=im*(1-w1)+b1*w1;o=o*(1-w2)+b2*w2;return np.clip(o+np.array(tint,np.float32)*np.exp(-(((vx-W*.4)/900)**2+((vy-H*foc)/800)**2))[...,None],0,255).astype(np.uint8)
def spin(a,t):
    a=a.copy();hs=cv2.inRange(a[:,300:916],(20,200,150),(120,255,230));ys,xs=np.nonzero(hs[500:1200]);cx,cy=608,None
    if len(ys):
        y0=int(np.median(ys))+500;cy=SPY;r=52;p=a[cy-r:cy+r,cx-r:cx+r].copy();R=cv2.getRotationMatrix2D((r,r),-t*400,1);q=cv2.warpAffine(p,R,(2*r,2*r),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);m=np.zeros((2*r,2*r),np.uint8);cv2.circle(m,(r,r),44,255,-1);a[cy-r:cy+r,cx-r:cx+r]=np.where(m[...,None]>0,q,p)
    return a
SPY=515
GR=np.array([255*(x/255.)**1.22 for x in range(256)],np.uint8)
dust=[(rg.random()*W,rg.random()*1250,rg.random()*2+1,rg.random()*6.28,rg.random()) for _ in range(75)]
def tint(o,al,be=0):return cv2.convertScaleAbs(o,alpha=al,beta=be)
def frame(i):
    t=i/FPS
    if t<3.7:
        on=0 if t<.12 else (.55 if t<.2 else 1);p=t/3.7;sc=phone([(.12,0,'hey'),(1.1,0,'why can I see everyone’s emails in your app?')],'2:47',t);im=glass('v_phone',sc,on,1.05);im=tint(im,1.) if on else tint(im,.35);bz=1.6*math.sin(t*300)*((.12<t<.54) or (.66<t<1.08))
        o=warp(im,g('v_phone')[1],78/36*BH,dx=bz/2275/3-.006+.010*p,dy=0,dz=.030*p,zoom=1.0+.16*ss(0,3.7,t));o=finish(o,i,.12)
    elif t<9:
        im,iv=g('v_face');p=(t-3.7)/5.3;o=warp(im,iv,58/36*BH,dx=.004-.008*p,dy=0,dz=.012*p,zoom=1+.10*p,breath=1.0*math.sin(t*1.9),br=1/1.0);o=cv2.LUT(o,GR);o=tint(o,1.0+.03*math.sin(t*12)*(t<4.6));o=finish(o,i,.10)
    elif t<15:
        im,iv=g('v_back');p=(t-9)/6;o=warp(im,iv,40/36*BH,dx=-.022+.044*p,dy=0,dz=.02+.14*p,zoom=1+.05*p,breath=1.4*math.sin(t*1.7),br=1/2.05);o=tint(o,1.12+.02*math.sin(t*11));o=finish(o,i,.26)
    elif t<16.6:
        p=(t-15)/1.6;o=finish(macro(spin(tall('scan_run'),t),608,560-30*p,1.02+.10*p,t,(16,12,6),.5),i,.2)
    elif t<18.4:
        p=(t-16.6)/1.8;k=math.exp(-(t-16.6)*7);o=macro(tall('scan_bad'),400+10*p,560+16*p,1.30+.10*p+.10*k,t,(8,8,30),.47);o=tint(o,1+.6*k);o=finish(o,i,.3)
    elif t<21.6:
        im,iv=g('v_side1');p=(t-18.4)/3.2;o=warp(im,iv,45/36*BH,dx=-.004+.004*p,dy=0,dz=.01+.03*p,zoom=1+.025*p,pan=-34,breath=1.2*math.sin(t*2),br=1/1.45);o=tint(o,1+.05*math.sin((t-18.4)*7.6));o=finish(o,i,.16)
    elif t<22.95:
        im,iv=g('v_hands');p=(t-21.6)/1.35;o=warp(im,iv,58/36*BH,dx=-.008+.016*p,dy=0,dz=.02*p,zoom=1.03+.03*p);o=finish(o,i,.08)
    elif t<24.4:
        p=(t-22.95)/1.45;a=tall('scan_bad')
        if t>23.55:
            a=a.copy();cv2.rectangle(a,(934,1841),(1128,1903),(61,255,200),4,cv2.LINE_AA)
        o=finish(macro(a,612,1838+12*p,.93+.03*p,t,(6,18,12),.5),i,.2)
    elif t<27.2:
        A,iv=g('v_side1');B,_=g('v_side2');p=(t-24.4)/2.8;k=ss(25.9,26.05,t);kw=dict(dx=-.002*p,dy=0,dz=.02+.03*p,zoom=1.01+.025*p,pan=-34,breath=1.2*math.sin(t*2),br=1/1.45);o=warp(A,iv,45/36*BH,**kw) if k<1 else None
        if k>0:q=warp(B,iv,45/36*BH,**kw);o=q if k==1 else cv2.addWeighted(o,1-k,q,k,0)
        o=tint(o,1+.55*math.exp(-abs(t-26.0)*8));o=finish(o,i,.17)
    elif t<30.4:
        im,iv=g('v_dawn');p=(t-27.2)/3.2;o=warp(im,iv,40/36*BH,dx=.018-.036*p,dy=0,dz=.15-.12*p,zoom=1.05-.04*p,breath=1.5*math.sin(t*1.6),br=1/2.05);o=tint(o,.97+.1*p);d=np.zeros((H,W),np.uint8)
        for x,y,r,f,v in dust:cv2.circle(d,(int(x+22*math.sin(t*.5+f)+t*8*v)%W,int(y-13*t*v+9*math.sin(t+f))%H),int(r),int(120*(.4+.6*abs(math.sin(t*.9+f)))),-1,cv2.LINE_AA)
        o=addl(o,cv2.GaussianBlur(d,(0,0),1.5),(.45,.62,.85));f=np.exp(-(((vx-190-90*p)/620)**2+((vy-560)/520)**2))*(14+30*p);o=np.clip(o+f[...,None]*np.array((.35,.62,1.)),0,255).astype(np.uint8);o=finish(o,i,.06)
    elif t<32.4:
        p=(t-30.4)/2;sc=phone([(20,0,'why can I see everyone’s emails in your app?'),(30.2,1,'try now'),(30.65,0,'...'),(31.35,0,'nothing shows up. you’re good.')],'6:58',t);bz=1.2*math.sin(t*300)*(31<t<31.3);im=glass('v_phoned',sc,1,1.);o=warp(im,g('v_phoned')[1],78/36*BH,dx=bz/2275/3+.005-.010*p,dy=0,dz=.012+.018*p,zoom=1.08+.07*p);o=finish(o,i,.05)
    else:
        u=t-32.4;pi=Image.new('RGB',(W,H),(4,4,5));d=ImageDraw.Draw(pi);mx=lambda c,a:tuple(int(4+(v-4)*a) for v in c);f=F(HF,82,640);up=ss(2.9,3.5,u)
        for k,(s,a) in enumerate((('Someone will check',.45),('your app.',.45),('Make sure it’s',2.3),('you first.',2.3))):
            q=ss(a,a+.45,u);d.text((W/2,640+k*98+(44 if k>1 else 0)+(1-q)*18),s,font=f,fill=mx((243,246,244),q),anchor='mm')
        q=ss(3.5,4.1,u)
        if q>0:
            w=F(HF,60,700);n=F(HF,60,400);tw=w.getlength('NEURAVON ')+n.getlength('Scan');x=W/2-(tw+92)/2;d.rounded_rectangle((x,1190,x+68,1258),17,fill=mx((200,255,61),q));cx,cy=x+34,1226;c=mx((11,13,2),q)
            d.arc((cx-22,cy-22,cx+22,cy+22),180,360,fill=c,width=7);d.arc((cx-11,cy-11,cx+11,cy+11),180,360,fill=c,width=6);d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c);d.line((cx,cy,cx+13,cy+16),fill=c,width=7)
            d.text((x+92,1225),'NEURAVON',font=w,fill=mx((243,246,244),q),anchor='lm');d.text((x+92+w.getlength('NEURAVON '),1225),'Scan',font=n,fill=mx((163,171,179),q),anchor='lm');d.text((W/2,1330),'neuravon-scan.vercel.app',font=F(HM,40,450),fill=mx((200,255,61),q),anchor='mm')
        o=finish(cv2.cvtColor(np.array(pi),cv2.COLOR_RGB2BGR),i,.35)
        if t>37.3:o=tint(o,1-ss(37.3,37.95,t))
    return sub(o,t)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(x) for x in sys.argv[2:]];im=[cv2.resize(frame(int(x*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in ts];k=5;rows=[np.hstack((im[a:a+k]+[np.zeros_like(im[0])]*k)[:k]) for a in range(0,len(im),k)];cv2.imwrite('sheet.jpg',np.vstack(rows))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-g','24','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
