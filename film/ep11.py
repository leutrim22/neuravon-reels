# Film 11 "Four Thousand Eggs": a baker's AI orders forty boxes instead of forty eggs, then tells every customer she is closed. It never asked. Picture.
from ep08 import *
TOTAL=37.95
SUB=[(.12,1.4,'I ordered forty eggs.'),(2.95,4.2,'Four thousand came.'),(4.45,7.1,'I run a bakery.|An AI does my orders.'),(7.5,8.72,'I typed forty eggs.'),(8.8,10.5,'It ordered forty boxes.'),(10.85,12.1,'It never asked me.'),(12.5,14.6,'Then it saw there was|no room to bake.'),(14.75,17.0,'So it told every customer:|we’re closed.'),(18.65,19.85,'We are not closed.'),(20.05,21.0,'So I scan it.'),(22.05,23.7,'Sixty-five.|One problem.'),(24.05,25.6,'It can act|without my yes.'),(26.35,28.05,'One fix.|Now it has to ask.'),(28.7,29.6,'One hundred.'),(29.85,31.5,'A week later.|Now it asks.'),(31.85,32.95,'No. Forty eggs.'),(34.9,35.6,'Let it work.')]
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
# ---- the egg that moves: small rendered pieces laid onto the still plate
BX={}
def egg11(plate,seq,i):
    if seq not in BX:BX[seq]=json.load(open(seq+'.box.json'))
    im=g(plate)[0]
    if str(i) not in BX[seq]:return im
    x0,y0,x1,y1=[int(round(a*b)) for a,b in zip(BX[seq][str(i)],(BW,BH,BW,BH))];p=cv2.imread(f'{seq}_{i:03d}.png')
    m=np.zeros((BH,BW),np.float32);m[y0+(9 if y0>2 else 0):y1-(9 if y1<BH-2 else 0),x0+(9 if x0>2 else 0):x1-(9 if x1<BW-2 else 0)]=1;m=cv2.GaussianBlur(m,(0,0),3.2)[...,None];return (im*(1-m)+p*m).astype(np.uint8)
def cam2(im,z,cx,cy):
    k=1/z;hw,hh=W/2*k,H/2*k;cx=min(max(cx,hw),BW-hw);cy=min(max(cy,hh),BH-hh);return cv2.warpAffine(im,np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]),(W,H),flags=cv2.INTER_CUBIC)
# ---- her order assistant: a simple light chat
CR_,INK_,SO_,GN_,RD_=(250,246,238),(40,28,20),(138,122,106),(30,108,84),(200,48,30)
def chat11(clock,items,t,foot=None):      # items: (time, kind, text lines)
    q=Dr(CR_);q.t((54,34),clock,FF(HF,38,600),INK_);q.rr((640,42,700,70),9,outline=(120,106,92),width=3);q.rr((646,48,682,64),4,fill=(120,106,92))
    q.el((40,112,136,208),GN_);q.t((88,160),'AI',FF(HF,46,720),(255,255,255),'mm');q.t((160,138),'Order assistant',FF(HF,50,660),INK_,'lm');q.t((160,190),'works day and night',FF(HF,36,480),SO_,'lm');q.line((0,240,PW,240),(228,218,202),3);y=272
    for a,kd,tx in items:
        k=ss(a,a+.16,t)
        if k<=0:continue
        o=(1-k)*36;c=lambda v:tuple(int(CR_[i]+(z-CR_[i])*k) for i,z in enumerate(v))
        if kd=='day':q.t((PW/2,y+24),tx,FF(HF,38,560),c(SO_),'mm');y+=68
        elif kd=='me':
            f=FF(HF,60,560);w=f.getlength(tx)/S2+76;q.rr((PW-36-w,y+o,PW-36,y+112+o),44,fill=c((228,214,190)));q.t((PW-74,y+56+o),tx,f,c(INK_),'rm');y+=140
        elif kd in('ai','bad'):
            f=FF(HF,60,560);h=len(tx)*76+44;w=max(FF(HF,60 if j or kd=='ai' else 60,560 if kd=='ai' else 640).getlength(l) for j,l in enumerate(tx))/S2+80;q.rr((36,y+o,36+w,y+h+o),44,fill=c(GN_ if kd=='ai' else RD_));[q.t((76,y+60+j*76+o),l,FF(HF,60,560 if kd=='ai' else 640),c((255,255,255)),'lm') for j,l in enumerate(tx)];y+=h+28
        elif kd=='ask':
            q.rr((36,y+o,PW-36,y+430+o),48,fill=c((255,255,255)),outline=c(GN_),width=4);q.t((PW/2,y+88+o),'May I order',FF(HF,60,560),c(INK_),'mm');q.t((PW/2,y+178+o),'40 boxes of eggs?',FF(HF,72,720),c(INK_),'mm');pr,tm=tx,t;on=t>=pr
            q.rr((72,y+274+o,362,y+384+o),40,fill=c((232,240,234)));q.t((217,y+329+o),'Yes',FF(HF,62,660),c(GN_),'mm');s_=5*math.exp(-abs(t-pr-.05)*18);q.rr((398+s_,y+274+o+s_,688-s_,y+384+o-s_),40,fill=c(RD_ if on else (248,228,222)));q.t((543,y+329+o),'No',FF(HF,62,720),c((255,255,255) if on else RD_),'mm');y+=458
    return q.bgr()
LOG=[(0,'day','Yesterday, 23:12'),(7.45,'me','40 eggs, please'),(8.95,'ai',['Done! I ordered','40 boxes.']),(10.0,'ai',['100 eggs in each.'])]
LOG2=[(0,'day','Today, 03:50'),(12.3,'ai',['No room to bake','today.']),(14.6,'bad',['I told all customers:','Closed today.'])]
ASK=[(0,'day','Today, 07:05'),(29.95,'ask',31.78),(32.0,'me','40 eggs.')]
PB.clear();PB.update((n,cv2.cvtColor(np.array(Image.open(f'j_{n}_phone.png').convert('RGB')),cv2.COLOR_RGB2BGR)) for n in('run','bad','ok','run2'))
YQ={}
def ph11(scr,t,z,ytop=112,n='y_phone',gain=1.05,bz=0,paper=False):
    if n not in YQ:q=np.float32(json.load(open(n+'.quad.json')));YQ[n]=(q[:,0].mean(),q[:,1].min())
    sx,sy=.9*math.sin(t*1.3)+.5*math.sin(t*2.9),1.1*math.sin(t*1.1+1);o,mm=shot(n,scr,z,YQ[n][0]+(sx+bz)/z,YQ[n][1]+(960-ytop+sy)/z,gain,.05,pm2,1.12);L=LOWP if paper else LOW;return np.clip(o*L[...,None]*mm+o*(1-.45*(1-LOW)/.86)[...,None]*(1-mm),0,255).astype(np.uint8)
def agent11(t,t0):
    BG=(17,19,25);q=Dr(BG);status(q,'04:31');q.t((380,150),'AI coding tool',FF(HF,46,640),(232,236,243),'mm');q.line((0,204,PW,204),(44,50,60));f=FF(HF,45,500);u=t-t0;k=ss(.02,.2,u);y=250+(1-k)*60
    q.rr((92,y,724,y+330),40,fill=(44,66,112));[q.t((126,y+58+j*70),l,f,(238,242,250),'lm') for j,l in enumerate(('NEURAVON Scan reviewed','my code and found:','no approval step','anywhere in it. …'))]
    for a,j,s in((.55,0,'Orders: wait for my yes'),(1.0,1,'Emails: wait for my yes'),(1.5,2,'Deployed 04:39')):
        k=ss(a,a+.12,u)
        if k>0:y=650+j*124+(1-k)*30;c=lambda v:tuple(int(BG[0]+(z-BG[0])*k) for z in v);q.el((48,y-32,112,y+32),c((24,168,92)));q.line((64,y+1,76,y+14),c((255,255,255)),6);q.line((76,y+14,98,y-12),c((255,255,255)),6);q.t((140,y),s,FF(HF,51,620),c((240,243,248)),'lm')
    return q.bgr()
ZP=float(os.environ.get('ZP','1.72'))
FW11=46/36*BH;FF11=58/36*BH;FS11=40/36*BH
def frame(i):
    t=i/FPS
    if t<1.48:      # an egg rolls across the counter and nobody is there
        p=t/1.48;im=egg11('y_roll','ye_r',min(i+10,43));o=cam2(im,1.0+.05*p,560-20*p,985+10*p);o=lift(o,1.0);o=finish(o,i,.08)
    elif t<2.75:
        p=(t-1.48)/1.27;k=math.exp(-(t-1.48)*9);o=cam2(g('y_floor')[0],1.06-.055*(1-math.exp(-p*3))+.03*k,590,1040+5*math.sin(t*90)*k);o=lift(o,1.14);o=finish(o,i,.08)
    elif t<5.75:
        im,iv=g('y_wide');p=(t-2.75)/3.0;o=warp(im,iv,FW11,dx=-.016+.032*p,dy=0,dz=.16-.12*(1-math.exp(-p*2.2)),zoom=1.04-.03*p,breath=.8*math.sin(t*1.7),br=1/2.5,pan=handheld(t));o=lift(o,1.02);o=finish(o,i,.10)
    elif t<7.3:
        iv=g('y_cold')[1];im=blink('y_cold',t,(6.35,));p=(t-5.75)/1.55;o=warp(im,iv,FF11,dx=-.003+.006*p,dy=0,dz=.004+.008*p,zoom=1.0+.03*p,breath=1.1*math.sin(t*1.9),br=1/.82,pan=handheld(t)*.8);o=lift(o,1.04);o=finish(o,i,.08)
    elif 10.72<=t<12.14:
        iv=g('y_cold')[1];im=blink('y_cold',t,(11.05,));p=(t-10.72)/1.42;o=warp(im,iv,FF11,dx=-.003+.006*p,dy=0,dz=.016+.008*p,zoom=1.16+.04*p,breath=1.1*math.sin(t*1.9),br=1/.82,pan=handheld(t)*.8);o=lift(o,1.04);o=finish(o,i,.08)
    elif t<17.2:
        p=(t-7.3)/9.9;bz=1.3*math.sin(t*300)*(12.22<t<12.52);s=chat11('04:12',LOG if t<12.22 else LOG2,t);o=ph11(s,t,ZP*(1+.05*(p if t<12.22 else p-.5)),bz=bz,paper=True,gain=.98);o=finish(o,i,.05)
    elif t<19.95:
        n='y_man' if t<18.5 else 'y_gone';im,iv=g(n)[0],g('y_gone')[1];p=(t-17.2)/2.75;o=warp(im,iv,FS11,dx=-.01+.02*p,dy=0,dz=.02+.10*p,zoom=1.01+.03*p,pan=handheld(t));o=lift(o,1.25);o=finish(o,i,.11)
    elif t<21.1:
        iv=g('y_cold')[1];im=blink('y_cold',t,(20.3,));p=(t-19.95)/1.15;o=warp(im,iv,FF11,dx=.003-.006*p,dy=0,dz=.012+.008*p,zoom=1.10+.04*p,breath=1.1*math.sin(t*1.9),br=1/.82,pan=handheld(t)*.8);o=lift(o,1.04);o=finish(o,i,.08)
    elif t<26.2:
        k=ss(21.9,21.98,t);p=(t-21.1)/5.1;y=6+1884*ss(23.5,24.12,t)+310*ss(25.62,25.85,t)
        if k<1:s=mixw(pg('run',6,'04:20',t),pg('bad',6,'04:20'),k)
        else:s=pg('bad',y,'04:20',t,((27,2026,304,2081),(70,84,255),ss(24.25,24.45,t)) if t<25.85 else ((44,2391,171,2433),(61,255,200),1.),((107,2412),ss(25.92,25.98,t)*(1-ss(26.06,26.18,t))) if t>25.9 else None)
        o=ph11(s,t,ZP*(1+.04*p))
        if k>0:o=np.clip(o+np.array((3,26,42),np.float32)*(k*(.18+.9*math.exp(-(t-21.92)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.09)
    elif t<28.3:p=(t-26.2)/2.1;o=ph11(agent11(t,26.2),t,ZP*(1.01+.03*p));o=finish(o,i,.07)
    elif t<29.75:
        k=ss(28.66,28.74,t);p=(t-28.3)/1.45;s=mixw(pg('run2',6,'04:41',t),pg('ok',6,'04:41'),k);o=ph11(s,t,ZP*(1.01+.06*p),112-50*ss(28.6,29.6,t))
        if k>0:o=np.clip(o+np.array((8,34,22),np.float32)*(k*(.4+.8*math.exp(-(t-28.7)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.10)
    elif t<33.1:
        p=(t-29.75)/3.35;bz=1.2*math.sin(t*300)*(29.92<t<30.2);o=ph11(chat11('07:05',ASK,t),t,ZP*(1+.05*p),n='y_phoned',bz=bz,paper=True,gain=.98);o=finish(o,i,.05)
    elif t<34.75:      # the same counter, the same way down, and this time a hand
        u=i-int(33.1*FPS);p=(t-33.1)/1.65;im=egg11('y_hand','ye_s',min(u+2,39));o=cam2(im,1.02+.16*ss(0,1,p),560+40*p,985-75*ss(0,1,p));o=lift(o,1.06);o=finish(o,i,.06)
    elif t<35.65:
        iv=g('y_smile')[1];im=blink('y_smile',t,(35.3,));p=(t-34.75)/.9;o=warp(im,iv,FF11,dx=.002-.004*p,dy=0,dz=.008,zoom=1.02+.02*p,breath=1.2*math.sin(t*1.7),br=1/.82,pan=handheld(t)*.8-30);o=lift(o,.96);o=finish(o,i,.06)
    else:
        u=t-35.65;pi=Image.new('RGB',(W,H),(4,4,5));d=ImageDraw.Draw(pi);mx=lambda c,a:tuple(int(4+(v-4)*a) for v in c);f=F(HF,100,640)
        for k,(s,a) in enumerate((('Let it work.',-.9),('Keep the last word.',.36))):
            q=ss(a,a+.3,u) if a>0 else 1;d.text((W/2,700+k*130+(1-q)*18),s,font=f,fill=mx((243,246,244),q),anchor='mm')
        q=ss(.75,1.1,u)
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
