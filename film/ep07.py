# Film 07 "Friday, 5:59": he ships, turns the lights off and goes; the scan after the deploy finds what he left open. Picture.
from ep05 import *
import ep01 as E1
TOTAL=37.9
SUB=[(.40,3.25,'Friday, 5:59.|Ship it. Lights off.'),(3.60,5.65,'Rule one:|never ship on a Friday.'),(5.95,7.6,'Rule two:|I always do.'),(8.55,10.3,'Nobody is there to see this.'),(12.25,14.9,'A hundred this morning.|Now, forty-seven.'),(15.2,17.35,'Every invoice.|Open to anyone.'),(17.75,20.3,'If I don’t look,|it stays open till Monday.'),(20.95,22.2,'The light turns green.'),(22.45,23.4,'I don’t move.'),(23.85,25.5,'One prompt. One thumb.'),(26.25,27.2,'Ship it again.'),(27.95,28.7,'Come on.'),(29.35,30.25,'One hundred.'),(30.85,31.8,'Now I cross.'),(33.4,34.4,'You can leave.')]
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
# ---- the office: three light states, his moving shadow, any picture on the monitor
SH=None
def shmask(t):      # 1 = light from the corridor lands here
    global SH
    if SH is None:
        z=np.load('shadow7_raw.npz');m=z['m'].astype(np.float32);d=z['d'];o=[]
        for q in m:
            bad=np.isnan(q);w=(~bad).astype(np.float32);q=np.where(bad,0,np.clip(q,0,1.1));q=cv2.GaussianBlur(q,(0,0),1.5)/np.maximum(cv2.GaussianBlur(w,(0,0),1.5),1e-3);o.append(np.clip((q-.05)/.88,0,1))
        SH=np.array(o)
    f=np.clip((t-.3)*12,0,len(SH)-1.001);k=int(f);return cv2.resize(SH[k]*(1-f+k)+SH[k+1]*(f-k),(BW,BH),interpolation=cv2.INTER_CUBIC)[...,None]
OFF={}
def lin_(n):
    if n not in OFF:OFF[n]=(cv2.imread(n+'.png').astype(np.float32)/255)**2.2
    return OFF[n]
def office(t):
    if t<.30:return g('f_lit')[0]
    if t<3.25:
        if ('o',int(t*FPS)) not in OFF:OFF[('o',int(t*FPS))]=np.clip((lin_('f_dark')+np.clip(lin_('f_door')-lin_('f_dark'),0,1)*np.clip(shmask(t),0,1)*.8)**(1/2.2)*255,0,255).astype(np.uint8)
        im=OFF.pop(('o',int(t*FPS)));k=ss(.30,.38,t);return im if k>=1 else mixw(g('f_lit')[0],im,k)
    return g('f_dark')[0]
MQ=np.float32(json.load(open('f_dark.quad.json'))).mean(0)
def off(scr,t,z,dx=0,dy=0,gain=1.,refl=.10):
    C['f_off']=(office(t),None);o,mm=shot('f_off',scr,z,MQ[0]+dx,MQ[1]+dy,gain,refl)
    if .3<=t<3.25:      # his shadow falls across the monitor too
        k=1/z;hw,hh=W/2*k,H/2*k;cx=min(max(MQ[0]+dx,hw),BW-hw);cy=min(max(MQ[1]+dy,hh),BH-hh);m=cv2.warpAffine(np.clip(shmask(t),0,1)[...,0],np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]),(W,H))[...,None];e=1-ss(2.1,3.0,t);o=(o*(1-mm*(1-m)*.34*e)).astype(np.uint8)
    return o,mm
def deploy(t):      # the host's page: the new version goes live
    w,h=1728,1080;i=Image.new('RGB',(w,h),(243,245,248));d=ImageDraw.Draw(i);done=t>=.95;k=ss(.95,1.12,t);tx=lambda x,y,s,z,wt,c,a='lm',f=HF:d.text((x,y),s,font=F(f,z,wt),fill=c,anchor=a)
    d.rectangle((0,0,w,112),fill=(255,255,255));d.line((0,112,w,112),fill=(220,224,230),width=3);d.ellipse((52,32,100,80),fill=(20,24,32));tx(124,57,'booking-app',46,660,(20,24,32));tx(1676,57,'Friday  17:59',58,680,(40,46,58),'rm')
    if done:
        r=int(150*(1+.10*math.exp(-(t-.95)*9)));d.ellipse((864-r,400-r,864+r,400+r),fill=(24,168,92));d.line([(796,404),(846,456),(938,352)],fill=(255,255,255),width=34,joint='curve');[d.ellipse((x-17,y-17,x+17,y+17),fill=(255,255,255)) for x,y in((796,404),(938,352))]
        tx(864,680,'Deployed',190,760,(20,24,32),'mm');tx(864,840,'New: invoices',76,520,(96,104,118),'mm')
    else:
        d.arc((734,270,994,530),t*420,t*420+250,fill=(70,132,250),width=30);tx(864,680,'Deploying',190,760,(120,128,142),'mm');tx(864,840,'New: invoices',76,520,(150,158,170),'mm')
    d.rounded_rectangle((264,950,1464,974),12,fill=(222,227,234));d.rounded_rectangle((264,950,264+1200*(1 if done else .86+.1*t),974),12,fill=(24,168,92) if done else (70,132,250));return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
def dm(n):
    if n not in MON:MON[n]=cv2.cvtColor(np.array(Image.open(f'd_{n}_big.png').convert('RGB')),cv2.COLOR_RGB2BGR)
    if n=='scan_run' and ('al',n) not in MON:a=MON[n];MON[n]=np.vstack([a[40:],a[-40:]]);MON[('al',n)]=1      # same scroll as the finished page
    return MON[n]
# ---- the phone: the real mobile dashboard
PB=dict((n,cv2.cvtColor(np.array(Image.open(f'd_{n}_phone.png').convert('RGB')),cv2.COLOR_RGB2BGR)) for n in('bad','ok','run2'));ST=176
def pscr(n,y,clock,t=0,mark=None,press=None):      # y: scroll in css pixels
    a=PB[n];o=np.zeros((PH*S2,PW*S2,3),np.uint8)+np.array((8,6,5),np.uint8);y0=int(y*4);c=a[y0:y0+PH*S2-ST];o[ST:ST+len(c)]=c
    if n=='run2':
        cx,cy,r=RC;cy=cy-y0+ST;o=turn(o,cx,cy,r,t)
    if mark:
        (x0,q0,x1,q1),col,al=mark
        if al>0:l=o.copy();cv2.rectangle(l,(x0*4,q0*4-y0+ST),(x1*4,q1*4-y0+ST),col,14,cv2.LINE_AA);o=cv2.addWeighted(o,1-al,l,al,0)
    if press:
        (x,yy),al=press;l=o.copy();cv2.circle(l,(int(x*4),int(yy*4-y0+ST)),150,(235,255,240),-1,cv2.LINE_AA);o=cv2.addWeighted(o,1-.45*al,l,.45*al,0)
    if clock not in FNT:
        q=Dr((5,6,8));status(q,clock);FNT[clock]=q.bgr()[:ST].copy()
    o[:ST]=FNT[clock];return o
def agent(t,t0):      # any AI coding tool: the prompt goes in, the fix comes back
    BG=(17,19,25);q=Dr(BG);status(q,'18:23');q.t((380,150),'AI coding tool',FF(HF,46,640),(232,236,243),'mm');q.line((0,204,PW,204),(44,50,60));f=FF(HF,45,500);u=t-t0
    k=ss(.02,.2,u);y=250+(1-k)*60;P_=['NEURAVON Scan checked','my live app and found:','1 Supabase table can be','read by anyone. …'];q.rr((92,y,724,y+330),40,fill=(44,66,112));[q.t((126,y+58+j*70),l,f,(238,242,250),'lm') for j,l in enumerate(P_)]
    for a,j,s in((.42,0,'invoices: private'),(.62,1,'storage: private'),(.85,2,'Deployed 18:24')):
        k=ss(a,a+.12,u)
        if k>0:y=650+j*124+(1-k)*30;c=lambda v:tuple(int(BG[0]+(z-BG[0])*k) for z in v);q.el((48,y-32,112,y+32),c((24,168,92)));q.line((64,y+1,76,y+14),c((255,255,255)),6);q.line((76,y+14,98,y-12),c((255,255,255)),6);q.t((140,y),s,FF(HF,56,620),c((240,243,248)),'lm')
    return q.bgr()
RC=(760,1168,92)
FQ=np.float32(json.load(open('f_phone.quad.json')));FC=FQ.mean(0);FT=FQ[:,1].min();LOW=1-np.clip((vy-1320)/90,0,1)*.86
def ph7(scr,t,z,ytop=118,dx=0,col=(0,0,0),bz=0,low=1.,bright=1.15):
    sx,sy=.9*math.sin(t*1.3)+.5*math.sin(t*2.9),1.1*math.sin(t*1.1+1);o,mm=shot('f_phone',scr,z,FC[0]+dx+(sx+bz)/z,FT+(960-ytop+sy)/z,1.06,.06,pm2,bright)
    o=np.clip(o+(1-mm)*np.array(col,np.float32)*np.exp(-(((vx-150)/700)**2+((vy-900)/900)**2))[...,None],0,255);return np.clip(o*(1-(1-LOW)*low)[...,None]*mm+o*(1-.30*(1-LOW)/.86)[...,None]*(1-mm)*1.25,0,255).astype(np.uint8)
LUT7=np.array([255*(x/255.)**.80 for x in range(256)],np.uint8)      # lifts the dark office
RD,GN=(7,9,44),(18,40,9)
FWW=64/36*BH;FFF=60/36*BH;FSG=62/36*BH;FOO=40/36*BH
def handheld(t):return .6*math.sin(t*1.3)+.4*math.sin(t*3.1)
def frame(i):
    t=i/FPS
    if t<5.75:
        p=t/5.75;o,mm=off(deploy(t),t,.95+.10*p+.06*ss(3.3,5.75,t),0,60+20*p,(.98-.14*ss(.3,.4,t)) if t>=.3 else .9,.12);o=tint(o,1.02+.26*ss(.3,.4,t));o=finish(o,i,.12)
    elif t<8.3:
        im,iv=g('f_wide');p=(t-5.75)/2.55;o=warp(im,iv,FWW,dx=.010-.020*p,dy=0,dz=.03+.10*p,zoom=1.01+.05*p,breath=.8*math.sin(t*1.7),br=1/3.2,pan=handheld(t));o=shade(o,1.28);o=finish(o,i,.13)
    elif t<12.0:
        q=ss(8.3,11.9,t);k=ss(10.42,10.5,t);s=turn(dm('scan_run'),864,587,54,t) if k<1 else None;s=dm('scan_bad') if k==1 else mixw(s,dm('scan_bad'),k);e=ss(10.3,11.6,t);o,mm=off(s,9,1.12+.10*q+.42*e,-70*e,40-30*e,.72)
        if k>0:o=np.clip(o+np.array((4,14,40),np.float32)*(k*(.35+.9*math.exp(-(t-10.45)*4)))*GLW,0,255).astype(np.uint8)
        o=shade(cv2.LUT(o,LUT7),1.35);o=finish(o,i,.13)
    elif t<17.5:
        y=6+859*ss(14.7,15.5,t);mk=((26,980,366,1072),(70,84,255),ss(15.75,15.95,t));p=(t-12)/5.5;on=ss(12.0,12.12,t);s=pscr('bad',y,'18:21',t,mk);o=ph7(s,t,1.56+.10*p,112,0,RD);o=tint(o,.2+.8*on);o=finish(o,i,.09)
    elif t<20.6:
        iv=g('f_cold')[1];im=blink('f_cold',t,(18.7,20.0));p=(t-17.5)/3.1;o=warp(im,iv,FFF,dx=-.004+.008*p,dy=0,dz=.004+.014*p,zoom=1.03+.09*p,breath=1.2*math.sin(t*1.9),br=1/.78,pan=handheld(t)*.8);o=shade(o,1.32);o=finish(o,i,.09)
    elif t<22.3:
        k=ss(20.93,20.99,t);im=mixw(g('f_red')[0],g('f_grn')[0],k);p=(t-20.6)/1.7;o=warp(im,g('f_red')[1],FSG,dx=-.006+.012*p,dy=0,dz=.02+.03*p,zoom=1.0+.04*p,pan=handheld(t));o=tint(o,1.12+.25*math.exp(-(t-20.95)*7)*(t>=20.95));o=finish(o,i,.17)
    elif t<23.7:
        im,iv=g('f_stay');p=(t-22.3)/1.4;o=warp(im,iv,FWW,dx=-.004+.008*p,dy=0,dz=.05+.06*p,zoom=1.03+.03*p,breath=.8*math.sin(t*1.7),br=1/3.2,pan=handheld(t));o=shade(o,1.34);l=o.astype(np.float32).mean(2,keepdims=True);o=np.clip(o*.74+l*np.array((.24,.25,.30)),0,255).astype(np.uint8);o=finish(o,i,.13)
    elif t<26.05:
        pr=ss(24.72,24.8,t)*(1-ss(24.9,25.15,t));y=1050+130*ss(23.7,24.5,t);mk=((46,1256,170,1297),(61,255,200),ss(24.76,24.84,t));p=(t-23.7)/2.35;s=pscr('bad',y,'18:22',t,mk,((108,1276),pr) if pr>0 else None);o=ph7(s,t,1.66+.05*p,112,0,GN);o=finish(o,i,.09)
    elif t<27.6:
        p=(t-26.05)/1.55;o=ph7(agent(t,26.05),t,1.62+.05*p,112,0,GN);o=finish(o,i,.07)
    elif t<30.4:
        k=ss(29.2,29.28,t);p=(t-27.6)/2.8;s=pscr('run2',6,'18:24',t) if k<1 else pscr('ok',6,'18:24');s=mixw(pscr('run2',6,'18:24',t),pscr('ok',6,'18:24'),k) if 0<k<1 else s;e=ss(29.15,30.2,t);o=ph7(s,t,1.58+.05*p+.20*e,112-120*e,0,RD if t<29.2 else GN)
        if k>0:o=np.clip(o+np.array((8,34,22),np.float32)*(k*(.4+.8*math.exp(-(t-29.24)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.10)
    elif t<32.2:
        iv=g('f_smile')[1];im=blink('f_smile',t,(31.75,));p=(t-30.4)/1.8;o=warp(im,iv,FFF,dx=.004-.008*p,dy=0,dz=.014-.006*p,zoom=1.08-.03*p,breath=1.3*math.sin(t*1.7),br=1/.78,pan=handheld(t)*.8);o=shade(o,1.32);o=finish(o,i,.09)
    elif t<33.2:
        im,iv=g('f_gone');p=(t-32.2);o=warp(im,iv,FWW,dx=.004-.008*p,dy=0,dz=.05+.05*p,zoom=1.04+.03*p,pan=handheld(t));o=shade(o,1.34);o=finish(o,i,.14)
    elif t<34.75:
        p=(t-33.2)/1.55;o,mm=off(dm('scan_ok'),9,1.26-.10*p,0,40,.74);o=np.clip(o+np.array((6,24,15),np.float32)*.5*GLW,0,255).astype(np.uint8);o=shade(cv2.LUT(o,LUT7),1.2);o=finish(o,i,.13)
    else:
        u=t-34.75;pi=Image.new('RGB',(W,H),(4,4,5));d=ImageDraw.Draw(pi);mx=lambda c,a:tuple(int(4+(v-4)*a) for v in c);f=F(HF,86,640)
        for k,(s,a) in enumerate((('You can leave.',-.9),('Something',.12),('should stay.',.12))):
            q=ss(a,a+.35,u) if a>0 else 1;d.text((W/2,650+k*110+(34 if k else 0)+(1-q)*18),s,font=f,fill=mx((243,246,244),q),anchor='mm')
        q=ss(1.25,1.65,u)
        if q>0:
            w=F(HF,60,700);n=F(HF,60,400);tw=w.getlength('NEURAVON ')+n.getlength('Scan');x=W/2-(tw+92)/2;d.rounded_rectangle((x,1130,x+68,1198),17,fill=mx((200,255,61),q));cx,cy=x+34,1166;c=mx((11,13,2),q)
            d.arc((cx-22,cy-22,cx+22,cy+22),180,360,fill=c,width=7);d.arc((cx-11,cy-11,cx+11,cy+11),180,360,fill=c,width=6);d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c);d.line((cx,cy,cx+13,cy+16),fill=c,width=7)
            d.text((x+92,1165),'NEURAVON',font=w,fill=mx((243,246,244),q),anchor='lm');d.text((x+92+w.getlength('NEURAVON '),1165),'Scan',font=n,fill=mx((163,171,179),q),anchor='lm');d.text((W/2,1270),'neuravon-scan.vercel.app',font=F(HM,40,450),fill=mx((200,255,61),q),anchor='mm')
        o=finish(cv2.cvtColor(np.array(pi),cv2.COLOR_RGB2BGR),i,.35)
        if t>37.4:o=tint(o,1-ss(37.4,37.88,t))
    return sub(o,t)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(x) for x in sys.argv[2:]];im=[cv2.resize(frame(int(x*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in ts];k=6;rows=[np.hstack((im[a:a+k]+[np.zeros_like(im[0])]*k)[:k]) for a in range(0,len(im),k)];cv2.imwrite('sheet.jpg',np.vstack(rows))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','format=yuv420p','-c:v','libx264','-b:v','9M','-maxrate','13M','-bufsize','18M','-preset','medium','-g','24','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
