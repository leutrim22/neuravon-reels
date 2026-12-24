# Film 02 "The Bill": someone used my key all night. Picture. (kit functions come from ep01)
from ep01 import *
import ep01 as E1
TOTAL=36.6
SUB=[(.35,2.85,'I slept eight hours.|My app didn’t.'),(3.35,4.95,'Ten friends have the link.'),(5.35,7.75,'So who used it|four thousand times?'),(8.7,10.1,'And it’s still going.'),(11.2,12.4,'So I scan it.'),(14.0,16.9,'My secret key.|Right there in the page.'),(17.8,19.2,'It always was.'),(19.8,22.7,'I move it to the server.|And kill the old one.'),(23.2,24.3,'Scan again.'),(24.95,25.8,'Clean.'),(26.4,28.6,'Next morning. 7 AM.'),(29.6,30.7,'Nothing.')]
subs=[]
for a,b,s in SUB:
    f=F(HF,60,580);i=Image.new('L',(W,190),0);d=ImageDraw.Draw(i);ls=s.split('|')
    for k,l in enumerate(ls):d.text((W/2,(45 if len(ls)>1 else 70)+k*74),l,font=f,fill=255,anchor='mm')
    m=np.array(i);subs.append((a,b,m,np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),13).astype(np.float32)*1.25,0,255)))
E1.subs[:]=subs
MK={}
def lay(n,scr,gain=1.,refl=.12,rnd=None):
    im=g(n)[0];h,w=scr.shape[:2]
    if n not in MK:
        q=np.float32(json.load(open(n+'.quad.json')));m=np.load('mm_'+DP.get(n,n)+'.npy').astype(np.float32);MK[n]=(q,cv2.GaussianBlur(m,(0,0),1.1))
    q,m=MK[n];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([q[3],q[2],q[1],q[0]]));sc=cv2.GaussianBlur(scr,(0,0),.8) if w>1000 else scr;a=cv2.warpPerspective(sc,M,(BW,BH),flags=cv2.INTER_AREA if w<1000 else cv2.INTER_LINEAR);mm=m
    if rnd is not None:mm=mm*cv2.warpPerspective(rnd,M,(BW,BH),flags=cv2.INTER_AREA)/255.
    mm=mm[...,None];return np.clip(im*(1-mm)+(a*gain+im.astype(np.float32)*refl)*mm,0,255).astype(np.uint8)
def grad(w,h,a,b):t=np.linspace(0,1,h)[:,None,None];return np.broadcast_to((np.array(a)*(1-t)+np.array(b)*t),(h,w,3)).astype(np.uint8).copy()
WG=Image.fromarray(grad(760,1644,(30,44,66),(12,16,26)));WW=Image.fromarray(grad(760,1644,(122,98,84),(52,46,52)))
def lock(clock,day,notes,t,warm=False):
    i=(WW if warm else WG).copy();d=ImageDraw.Draw(i,'RGBA');d.text((380,150),day,font=F(HF,42,520),fill=(236,240,247,230),anchor='mm');d.text((380,290),clock,font=F(HF,210,560),fill=(250,251,253),anchor='mm')
    vis=[n for n in notes if t>=n[0]][-4:];y=470.;f1,f2,f3=F(HF,36,600),F(HF,54,640),F(HF,32,480)
    for k,(a,n) in enumerate(reversed(vis)):
        q=ss(a,a+.22,t);hh=196
        if k==0:y0=y-(1-q)*70;al=int(238*q);y+=(hh+18)*q
        else:y0=y;al=238;y+=hh+18
        if y0>1500:break
        d.rounded_rectangle((30,y0,730,y0+hh),42,fill=(236,240,246,al));r=lambda v:(*v,int(255*q) if k==0 else 255)
        d.rounded_rectangle((60,y0+40,176,y0+156),30,fill=r((226,74,52)))
        for j,bh in enumerate((22,40,66)):d.rounded_rectangle((86+j*24,y0+130-bh,102+j*24,y0+130),4,fill=r((255,255,255)))
        d.text((204,y0+62),'Usage alert',font=f1,fill=r((88,97,112)),anchor='lm');d.text((700,y0+62),'now' if k==0 else '',font=f3,fill=r((128,136,150)),anchor='rm');d.text((204,y0+126),n,font=f2,fill=r((18,22,30)),anchor='lm')
    return cv2.cvtColor(np.array(i.convert('RGB')),cv2.COLOR_RGB2BGR)
N1=[(.12,'500 requests'),(.72,'1,000 requests'),(1.32,'2,000 requests'),(1.95,'3,000 requests'),(5.5,'3,500 requests'),(6.35,'4,000 requests')]
BZ=[a for a,_ in N1]
rq=np.random.default_rng(4);XG=np.arange(97);YG=np.where(XG<58,rq.random(97)*7*(rq.random(97)>.75),0);YG=np.where(XG>=58,20+150*((XG-58)/38.)**1.15+rq.normal(size=97)*16,YG)
def graph(t):
    w,h=1728,1080;i=Image.new('RGB',(w,h),(244,246,249));d=ImageDraw.Draw(i,'RGBA');d.rectangle((0,0,w,104),fill=(255,255,255));d.line((0,104,w,104),fill=(222,226,232),width=2);d.rounded_rectangle((56,30,100,74),12,fill=(226,74,52));d.text((122,52),'my-saas',font=F(HF,40,650),fill=(20,24,32),anchor='lm');d.text((1672,52),'API usage',font=F(HF,34,480),fill=(110,118,132),anchor='rm')
    n=4012+int(max(0,t-7.9)*21);d.text((60,176),'Requests since midnight',font=F(HF,42,520),fill=(96,104,118),anchor='lm');d.text((56,292),f'{n:,}',font=F(HF,176,700),fill=(214,52,34),anchor='lm')
    x0,x1,y0,y1=70,1660,470,980
    for k in range(4):y=y1-(y1-y0)*k/3;d.line((x0,y,x1,y),fill=(214,219,227),width=2)
    for s,k in(('18:00',12),('00:00',50),('07:00',94)):d.text((x0+(x1-x0)*k/96,1030),s,font=F(HF,32,480),fill=(120,128,142),anchor='mm')
    p=ss(7.7,9.6,t)*.72+.28;nn=max(2,int(97*p));X=[x0+(x1-x0)*k/96 for k in range(nn)];Y=[y1-(y1-y0)*max(0,YG[k])/190 for k in range(nn)];
    if nn>=97:Y[-1]-=14*math.sin(t*9)
    d.polygon([(X[0],y1)]+list(zip(X,Y))+[(X[-1],y1)],fill=(226,74,52,46));d.line(list(zip(X,Y)),fill=(214,52,34),width=8,joint='curve');r=13+5*math.sin(t*8);d.ellipse((X[-1]-r,Y[-1]-r,X[-1]+r,Y[-1]+r),fill=(214,52,34));return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
MON={}
def mon(n):
    if n not in MON:MON[n]=cv2.cvtColor(np.array(Image.open(f'k_{n}_mon.png').convert('RGB')),cv2.COLOR_RGB2BGR)
    return MON[n]
def turn(a,cx,cy,r,t):
    a=a.copy();p=a[cy-r:cy+r,cx-r:cx+r].copy();q=cv2.warpAffine(p,cv2.getRotationMatrix2D((r,r),-t*400,1),(2*r,2*r),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);m=np.zeros((2*r,2*r),np.uint8);cv2.circle(m,(r,r),r-2,255,-1);a[cy-r:cy+r,cx-r:cx+r]=np.where(m[...,None]>0,q,p);return a
def kt(n):return tall('k_'+n)
def mixw(a,b,k):return a if k<=0 else b if k>=1 else cv2.addWeighted(a,1-k,b,k,0)
def shake(t):return sum(math.sin(t*300)*(a<t<a+.34) for a in BZ)
FP=82/36*BH;FB=57/36*BH;FS=50/36*BH;FK=62/36*BH
def side(scr,t,p,z0=1.0,gain=1.):
    im=lay('w_side',scr,gain,.10);return warp(im,g('w_side')[1],FS,dx=0,dy=0,zoom=z0*(1.02+.05*p),pan=-58+14*p)
def frame(i):
    t=i/FPS
    if t<3.0:
        on=t>=.12;p=t/3;im=lay('w_phone',lock('7:00','Thursday',N1,t),1.02 if on else .0,.12,pm);im=im if on else tint(im,.55);o=warp(im,g('w_phone')[1],FP,dx=0,dy=0,zoom=1.0+.045*p,pan=24+8*p+shake(t)*1.7);o=finish(o,i,.14)
    elif t<5.2:
        p=(t-3)/2.2;k=ss(3.32,3.42,t);kw=dict(dx=.006-.012*p,dy=0,dz=.02+.04*p,zoom=1.04+.05*p,breath=1.1*math.sin(t*1.8),br=1/1.02);o=warp(mixw(g('w_bed1')[0],g('w_bed2')[0],k),g('w_bed1')[1],FB,**kw);o=cv2.multiply(tint(o,1.10+.05*math.sin((t-3)*6)),BD,scale=1/255.);o=finish(o,i,.08)
    elif t<7.9:
        p=(t-5.2)/2.7;im=lay('w_phone',lock('7:00','Thursday',N1,t),1.02,.12,pm);o=warp(im,g('w_phone')[1],FP,dx=0,dy=0,zoom=1.24+.12*p,pan=-108-30*p+shake(t)*1.7);o=finish(o,i,.12)
    elif t<11.0:
        p=(t-7.9)/3.1;o=side(graph(t),t,p,1.16+.10*p,.86);o=tint(o,1.04);o=finish(o,i,.07)
    elif t<12.9:
        p=(t-11)/1.9;o=finish(macro(spin(kt('scan_run'),t),608,560-24*p,.90+.07*p,t,(16,12,6),.45,.03),i,.2)
    elif t<17.2:
        q=ss(13.75,14.7,t);p=(t-12.9)/4.3;k=math.exp(-(t-12.9)*7);a=kt('scan_bad');ky=ss(15.0,15.25,t);a=a.copy() if ky>0 else a;ky>0 and cv2.rectangle(a,(66,1378),(1150,1431),tuple(int(v*ky) for v in(70,84,255)),4,cv2.LINE_AA);o=macro(a,430+(612-430)*q,600+(1350-600)*q+14*p,1.28+.02*p+.10*k-.375*q+.05*ss(14.8,17.2,t),t,(8,10,26),.44,.05-.028*q);o=tint(o,1+.5*k);o=cv2.multiply(o,DK,scale=1/255.) if q>.5 else o;o=finish(o,i,.24)
    elif t<19.6:
        im,iv=g('w_kface');p=(t-17.2)/2.4;o=warp(im,iv,FK,dx=.004-.008*p,dy=0,dz=.012+.018*p,zoom=1.02+.07*p,breath=1.*math.sin(t*1.9),br=1/.87);o=tint(o,1.03);o=finish(o,i,.07)
    elif t<23.0:
        p=(t-19.6)/3.4;a=kt('scan_bad')
        if t>21.4:a=a.copy();cv2.rectangle(a,CP[0],CP[1],(61,255,200),4,cv2.LINE_AA)
        o=finish(macro(a,612,1640+14*p,.90+.03*p,t,(6,18,12),.44,.022),i,.2)
    elif t<25.9:
        p=(t-23)/2.9;k=ss(24.66,24.76,t);s=turn(mon('scan_run'),*SPM,t) if k<1 else None;s=mon('scan_ok') if k==1 else mixw(s,mon('scan_ok'),k);o=side(s,t,p,1.24+.06*p,1.25)
        if k>0:o=np.clip(o+np.array((6,30,20),np.float32)*(k*(.55+.4*math.exp(-(t-24.7)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.14)
    elif t<28.9:
        p=(t-25.9)/3;im=lay('w_phonew',lock('7:00','Friday',[],t,True),.98,.12,pm);o=warp(im,g('w_phone')[1],FP,dx=0,dy=0,zoom=1.0+.045*p,pan=24+8*p);o=finish(o,i,.09)
    elif t<31.1:
        p=(t-28.9)/2.2;o=warp(g('w_bed3')[0],g('w_bed1')[1],FB,dx=-.006+.012*p,dy=0,dz=.06-.03*p,zoom=1.07-.03*p,breath=1.7*math.sin(t*1.5),br=1/1.02);o=cv2.multiply(tint(o,1.18),BD,scale=1/255.);o=cv2.merge([cv2.convertScaleAbs(c,alpha=k) for c,k in zip(cv2.split(cv2.addWeighted(o,.8,cv2.cvtColor(cv2.cvtColor(o,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.2,0)),(1.0,1.0,1.05))]);d=np.zeros((H,W),np.uint8)
        for x,y,r,f,v in dust:cv2.circle(d,(int(x+22*math.sin(t*.5+f)+t*8*v)%W,int(y-13*t*v+9*math.sin(t+f))%H),int(r),int(80*(.4+.6*abs(math.sin(t*.9+f)))),-1,cv2.LINE_AA)
        o=addl(o,cv2.GaussianBlur(d,(0,0),1.5),(.6,.75,.85));o=finish(o,i,.06)
    else:
        u=t-31.1;pi=Image.new('RGB',(W,H),(4,4,5));d=ImageDraw.Draw(pi);mx=lambda c,a:tuple(int(4+(v-4)*a) for v in c);f=F(HF,86,640)
        for k,(s,a) in enumerate((('A secret in your app',.40),('isn’t a secret.',1.65))):
            q=ss(a,a+.45,u);d.text((W/2,730+k*112+(1-q)*18),s,font=f,fill=mx((243,246,244),q),anchor='mm')
        q=ss(3.0,3.6,u)
        if q>0:
            w=F(HF,60,700);n=F(HF,60,400);tw=w.getlength('NEURAVON ')+n.getlength('Scan');x=W/2-(tw+92)/2;d.rounded_rectangle((x,1130,x+68,1198),17,fill=mx((200,255,61),q));cx,cy=x+34,1166;c=mx((11,13,2),q)
            d.arc((cx-22,cy-22,cx+22,cy+22),180,360,fill=c,width=7);d.arc((cx-11,cy-11,cx+11,cy+11),180,360,fill=c,width=6);d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c);d.line((cx,cy,cx+13,cy+16),fill=c,width=7)
            d.text((x+92,1165),'NEURAVON',font=w,fill=mx((243,246,244),q),anchor='lm');d.text((x+92+w.getlength('NEURAVON '),1165),'Scan',font=n,fill=mx((163,171,179),q),anchor='lm');d.text((W/2,1270),'neuravon-scan.vercel.app',font=F(HM,40,450),fill=mx((200,255,61),q),anchor='mm')
        o=finish(cv2.cvtColor(np.array(pi),cv2.COLOR_RGB2BGR),i,.35)
        if t>35.9:o=tint(o,1-ss(35.9,36.55,t))
    return sub(o,t)
BD=cv2.merge([(255*(1-.42*np.clip((vy-880)/750,0,1)**1.1)).astype(np.uint8)]*3)
DK=cv2.merge([(255*(1-.72*np.clip((vy-1330)/70,0,1))).astype(np.uint8)]*3)
GLW=np.exp(-(((vx-420)/520)**2+((vy-1050)/520)**2))[...,None]
CP=((933,1479),(1130,1542));SPM=(864,505,36)
E1.DP.update(w_phonew='w_phone',w_bed2='w_bed1',w_bed3='w_bed1')
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(x) for x in sys.argv[2:]];im=[cv2.resize(frame(int(x*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in ts];k=5;rows=[np.hstack((im[a:a+k]+[np.zeros_like(im[0])]*k)[:k]) for a in range(0,len(im),k)];cv2.imwrite('sheet.jpg',np.vstack(rows))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-g','24','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
