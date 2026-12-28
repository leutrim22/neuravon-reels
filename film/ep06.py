# Film 06 "The Button": his mother taps "Win a trip" and all her photos vanish from the app he built. Picture.
from ep05 import *
TOTAL=38.0
SUB=[(.45,2.12,'My mother presses|one button.'),(2.5,4.75,'And every photo she has|disappears.'),(5.1,6.8,'She thought she was|winning a trip.'),(7.2,8.2,'“What did I do?”'),(8.85,10.3,'Nothing, Mom. I did.'),(10.5,12.25,'I built that photo app|for her.'),(12.75,13.65,'She saw this.'),(14.0,16.7,'And this was hiding behind it.|My app.'),(17.05,18.95,'One tap.|Straight through the glass.'),(19.4,20.95,'I scan it.|Ninety-two.'),(21.15,22.1,'Looks fine.'),(22.4,24.2,'The missing eight?|Her photos.'),(24.65,26.0,'One line closes it.'),(27.55,29.1,'Now my app|can’t be hidden.'),(29.45,30.75,'And I kept a backup.'),(31.1,32.4,'She presses it again.'),(33.15,34.3,'Still no trip.')]
subs=[]
for a,b,s in SUB:
    f=F(HF,60,600);i=Image.new('L',(W,190),0);d=ImageDraw.Draw(i);ls=s.split('|')
    for k,l in enumerate(ls):d.text((W/2,(45 if len(ls)>1 else 70)+k*74),l,font=f,fill=255,anchor='mm')
    m=np.array(i);subs.append((a,b,m,np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((11,11))),(0,0),15).astype(np.float32)*1.45,0,255)))
def sub(im,t):
    for a,b,m,sh in subs:
        if a-.05<=t<b+.15:
            y=1400;k=ss(a-.05,a+.12,t)*(1-ss(b,b+.15,t));q=im[y:y+190];x=q.astype(np.float32)*(1-(sh[...,None]/255.)*.80*k);x=x*(1-m[...,None]/255.*k)+np.array((240,246,250))*(m[...,None]/255.*k);im[y:y+190]=x.astype(np.uint8)
    return im
# ---- the two pages, 1120x1602. The button sits at the same place on both
TWP,THP=1120,1602;BB=(130,590,990,812)
def vgrad(w,h,a,b):t=np.linspace(0,1,h)[:,None,None];return Image.fromarray((np.array(a)*(1-t)+np.array(b)*t+np.zeros((h,w,3))).astype(np.uint8))
def ctext(d,x,y,s,z,wt,c,a='mm'):d.text((x,y),s,font=F(HF,z,wt),fill=c,anchor=a)
def plane(i,x,y,s,c):
    im=Image.new('L',(400,400),0);d=ImageDraw.Draw(im);d.rounded_rectangle((40,184,360,216),16,fill=255);d.polygon([(170,190),(230,190),(150,40),(118,40)],fill=255);d.polygon([(170,210),(230,210),(150,360),(118,360)],fill=255);d.polygon([(50,190),(88,190),(58,126),(34,126)],fill=255);d.polygon([(50,210),(88,210),(58,274),(34,274)],fill=255);im=im.rotate(24,resample=Image.BICUBIC).resize((s,s));i.paste(c,(x-s//2,y-s//2),im)
def promo(state=0):      # 0 waiting, 1 pressed, 2 thanks
    i=vgrad(TWP,THP,(58,176,232),(176,232,240));d=ImageDraw.Draw(i);d.ellipse((760,70,980,290),fill=(255,222,96))
    for x,y,s in((150,470,1.),(860,420,.8)):[d.ellipse((x+a*s,y+b*s,x+(a+r)*s,y+(b+r*.7)*s),fill=(240,250,253)) for a,b,r in((0,30,130),(70,0,160),(170,26,130))]
    d.rectangle((0,1180,TWP,THP),fill=(26,142,186));[d.polygon([(0,THP)]+[(x,y0+14*math.sin(x/61.+y0)) for x in range(0,TWP+8,8)]+[(TWP,THP)],fill=c) for y0,c in((1250,(20,126,170)),(1340,(248,222,164)))]
    d.line((900,1420,930,1130),fill=(122,78,44),width=26)
    for a in range(7):q=math.radians(-180+a*30);d.polygon([(930,1130),(930+190*math.cos(q)-20*math.sin(q),1130+130*math.sin(q)+54),(930+110*math.cos(q),1130+110*math.sin(q)-24)],fill=(34,132,84))
    plane(i,270,220,240,(255,255,255));ctext(d,560,400,'You’re invited!',64,620,(255,255,255));ctext(d,560,500,'One tap. One dream.',76,700,(12,62,104))
    x0,y0,x1,y1=BB;o=10 if state==1 else 0;d.rounded_rectangle((x0,y0+16,x1,y1+16),70,fill=(170,42,40));d.rounded_rectangle((x0,y0+o,x1,y1+o),70,fill=(255,92,72) if state!=1 else (226,66,50));ctext(d,470 if state<2 else 560,(y0+y1)/2+o,'Win a trip' if state<2 else 'Thank you!',128 if state<2 else 124,780,(255,255,255));ctext(d,560,930,'Good luck!' if state else 'Free. No sign-up.',62,620,(12,62,104));return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
def scene(k,w,h):      # painted holiday pictures
    q=np.random.default_rng(k);w2,h2=w*2,h*2
    if k==0:i=vgrad(w2,h2,(66,46,110),(255,150,80));d=ImageDraw.Draw(i);d.ellipse((w*.75,h*.95,w*1.25,h*.95+w*.5),fill=(255,226,150));d.rectangle((0,int(h*1.3),w2,h2),fill=(70,52,96));[d.line((w-r,h*1.3+j*18,w+r,h*1.3+j*18),fill=(255,190,120),width=6) for j,r in enumerate((90,60,76,40,54,26,30))]
    elif k==1:i=vgrad(w2,h2,(120,186,226),(224,238,242));d=ImageDraw.Draw(i);d.polygon([(0,h*1.5),(w*.6,h*.5),(w*1.1,h*1.3),(w*1.5,h*.7),(w2,h*1.4),(w2,h2),(0,h2)],fill=(92,112,134));d.polygon([(w*.6,h*.5),(w*.46,h*.75),(w*.6,h*.7),(w*.72,h*.76)],fill=(246,248,250));d.polygon([(0,h2),(0,h*1.5),(w*.8,h*1.36),(w2,h*1.6),(w2,h2)],fill=(74,122,66))
    elif k==2:
        i=vgrad(w2,h2,(94,52,46),(48,26,28));d=ImageDraw.Draw(i);d.rounded_rectangle((w*.45,h*1.05,w*1.55,h*1.6),24,fill=(246,226,204));d.rounded_rectangle((w*.45,h*1.05,w*1.55,h*1.2),24,fill=(226,92,104));d.rectangle((w*.25,h*1.6,w*1.75,h*1.66),fill=(214,196,170))
        for j in range(5):x=w*(.62+j*.19);d.rectangle((x-6,h*.80,x+6,h*1.05),fill=(120,190,214));d.ellipse((x-13,h*.68,x+13,h*.81),fill=(255,214,110))
    else:i=vgrad(w2,h2,(136,204,232),(236,244,240));d=ImageDraw.Draw(i);d.rectangle((0,h*1.1,w2,h2),fill=(44,136,170));d.polygon([(w*.7,h*1.2),(w*1.4,h*1.2),(w*1.25,h*1.36),(w*.85,h*1.36)],fill=(190,60,44));d.polygon([(w*1.02,h*.45),(w*1.02,h*1.14),(w*1.42,h*1.14)],fill=(250,248,240));d.polygon([(w*.98,h*.6),(w*.98,h*1.14),(w*.72,h*1.14)],fill=(236,230,214))
    a=np.array(i.resize((w,h),Image.LANCZOS)).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),1.4)+q.normal(size=(h,w,1))*5;return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def cropim(n,x,y,w,tw,th,al=1.12):
    p=n+'.png' if os.path.exists(n+'.png') else 'p_face.png';im=cv2.imread(p);k=im.shape[1]/1152;h=int(w*th/tw);im=im[int(y*k):int((y+h)*k),int(x*k):int((x+w)*k)];return Image.fromarray(cv2.cvtColor(cv2.resize(tint(im,al,6),(tw,th),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB))
PT_=[(40+i*352,y,336,h) for y,h in((200,350),(866,330),(1212,330)) for i in range(3)]
def album(gone=lambda k:0.,press=0,msg=0.,back=0):      # gone(k): 0 there .. 1 deleted
    i=Image.new('RGB',(TWP,THP),(247,245,240));d=ImageDraw.Draw(i);ctext(d,44,100,'Our photos',84,760,(28,30,36),'lm');ctext(d,1076,104,'Mom’s album',46,540,(128,126,120),'rm');x0,y0,x1,y1=BB;c=(206,40,36) if not press else (146,18,20)
    if back:d.rounded_rectangle(BB,70,fill=(44,122,84));ctext(d,560,(y0+y1)/2,'Restored from backup',72,700,(255,255,255))
    else:d.rounded_rectangle(BB,70,fill=c);ctext(d,560,(y0+y1)/2,'Delete all photos',92,740,(255,255,255))
    for k,(x,y,w,h) in enumerate(PT_):
        d.rounded_rectangle((x,y,x+w,y+h),26,fill=(212,208,200));q=1-gone(k)
        if q>.01:
            p=PIX[k];s=.80+.20*q;w2,h2=int(w*s),int(h*s);m=Image.new('L',(w2,h2),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w2-1,h2-1),26,fill=int(255*q));i.paste(p.resize((w2,h2)),(int(x+(w-w2)/2),int(y+(h-h2)/2)),m)
    if msg>0:
        ov=Image.new('L',(TWP,THP),0);e=ImageDraw.Draw(ov);e.rounded_rectangle((180,1000,940,1250),40,fill=int(255*msg));i.paste((30,32,38),(0,0),ov);ctext(d,560,1085,'0 photos',96,760,tuple(int(30+225*msg) for _ in range(3)));ctext(d,560,1185,'Everything was deleted',50,520,tuple(int(30+160*msg) for _ in range(3)))
    return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
def refused():
    i=Image.new('RGB',(TWP,THP),(56,60,68));d=ImageDraw.Draw(i);lockc=(200,255,61);d.arc((470,470,650,690),180,360,fill=lockc,width=34);[d.rectangle((x,572,x+34,610),fill=lockc) for x in(470,616)];d.rounded_rectangle((420,590,700,830),36,fill=lockc);d.ellipse((534,670,586,722),fill=(40,44,40));d.rounded_rectangle((550,700,570,770),8,fill=(40,44,40));ctext(d,560,950,'my-saas.example',72,720,(244,246,248));ctext(d,560,1040,'refused to connect.',62,540,(190,196,206));return cv2.cvtColor(np.array(i),cv2.COLOR_RGB2BGR)
PIX=[cropim('m_smile',250,440,820,336,350,1.05),scene(0,336,350),cropim('w_bed3',90,520,900,336,350),scene(2,336,330),cropim('w_kface',190,470,800,336,330),scene(1,336,330),scene(3,336,330),cropim('w_side',230,130,420,336,330,1.3),cropim('v_dawn',300,250,800,336,330,1.4)]
PR=[promo(k) for k in(0,1,2)];AL0=album();REF=refused()
# ---- kitchen shots
trm=np.zeros((THP,TWP),np.uint8);cv2.rectangle(trm,(0,0),(TWP,THP),255,-1)
def tapplate(k):      # the hand moves, the rest of the plate stays
    n='m_tap%d'%k if k else 'm_tap'
    if k and n not in C and os.path.exists(n+'.png'):
        a=g('m_tap');b_=cv2.imread(n+'.png');x0,y0,x1,y1=[int(v*q) for v,q in zip(json.load(open(n+'.box.json')),(BW,BH,BW,BH))];m=np.zeros((BH,BW),np.float32);m[y0+30:y1-30,x0+30:]=1;m=cv2.GaussianBlur(m,(0,0),9)[...,None];C[n]=((a[0]*(1-m)+b_*m).astype(np.uint8),a[1])
    return n
def tapshot(scr,k,z,dx=0,dy=0):return shot(tapplate(k),scr,z,TC[0]+dx,TC[1]+dy,.93,.10,None,.80)[0]
TC=np.float32(json.load(open('m_tap.quad.json'))).mean(0) if os.path.exists('m_tap.quad.json') else np.float32((470,900))
TB=np.float32(json.load(open('m_tab.quad.json'))).mean(0) if os.path.exists('m_tab.quad.json') else np.float32((570,900))
def lifts(t,c,up=.55):      # which hand plate: comes down, touches at c, goes up again
    u=t-c
    if u<0:v=-u/.17
    elif u<up:v=0
    else:v=(u-up)/.22
    return 0 if v<=.05 else 1 if v<.42 else 2 if v<.8 else 3
WM=np.dstack([np.float32(.96)*np.ones((H,W),np.float32),np.ones((H,W),np.float32),np.float32(1.0)*np.ones((H,W),np.float32)])
LOW=1-np.clip((vy-1300)/230,0,1)*.42
S_CURVE=np.array([255*np.clip((x/255.)+.050*math.sin((x/255.-.5)*2*math.pi)*(1 if x>0 else 0),0,1) for x in range(256)],np.uint8)
def sunny(o,k=1.):o=cv2.LUT(o,S_CURVE);return np.clip(o*WM*(k*LOW)[...,None],0,255).astype(np.uint8)
# ---- two sheets of glass in a dark studio: a small 3D camera, pages laid on with perspective
PWs,PHs=1.0,THP/TWP
def cam3(p,yaw,pitch,dist,cx,cy,f=1500):
    p=np.asarray(p,np.float64);c,s=math.cos(yaw),math.sin(yaw);x=p[:,0]*c+p[:,2]*s;z=-p[:,0]*s+p[:,2]*c;y=p[:,1];c2,s2=math.cos(pitch),math.sin(pitch);y2=y*c2-z*s2;z2=y*s2+z*c2;d=dist-z2;return np.float32(np.stack([cx+f*x/d,cy-f*y2/d],1))
def sheet(z,yb=0.):return [(-PWs/2,yb+PHs,z),(PWs/2,yb+PHs,z),(PWs/2,yb,z),(-PWs/2,yb,z)]
def layp(o,tex,q,al,bright=1.,soft=0,fade=None):
    h,w=tex.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q);a=cv2.warpPerspective(tex,M,(W,H),flags=cv2.INTER_AREA).astype(np.float32);m0=np.full((h,w),255,np.uint8) if fade is None else fade;m=cv2.warpPerspective(m0,M,(W,H),flags=cv2.INTER_AREA).astype(np.float32)/255.
    if soft:a=cv2.GaussianBlur(a,(0,0),soft);m=cv2.GaussianBlur(m,(0,0),soft)
    if al<1 or fade is not None:pass
    m=m[...,None]*al;return o*(1-m)+a*bright*m
RF=np.tile(np.linspace(0,1,THP)[:,None]**3.2*255,(1,TWP)).astype(np.uint8)
FLOOR=None
def studio(t,yaw,gap,A,B_,af,ab,tapu=-1,solid=0.,dist=3.0,cx=540,cy=1235,pitch=.07):
    q=cam3(sheet(gap/2)+sheet(-gap/2),yaw,pitch,dist,0,cy);cx=540-(q[:,0].min()+q[:,0].max())/2
    P=lambda p:cam3(p,yaw,pitch,dist,cx,cy);o=np.zeros((H,W,3),np.float32);hz=cy-60;o+=np.array((26,17,12))*np.exp(-(((vx-560)/760)**2+((vy-760)/700)**2))[...,None]*1.25+np.array((9,7,6));fl=np.clip((vy-hz)/420,0,1)*np.exp(-np.clip(vy-hz,0,None)/520);o+=fl[...,None]*np.array((26,19,14))
    zf,zb=gap/2,-gap/2
    for z,tex,al in((zb,B_,ab),(zf,A,af)):      # reflections on the floor
        q=P([(x,-y,zz) for x,y,zz in sheet(z)]);r=layp(np.zeros_like(o),tex,q,1.,1.,5,RF);o+=r*.26*al
    def edge(o,z,al,col=(196,214,170)):      # the thickness of the glass, on the side we can see
        w=.030;s=1 if yaw<0 else -1;x=s*PWs/2;q=P([(x,PHs,z),(x,PHs,z-w),(x,0,z-w),(x,0,z)]);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[(q*16).astype(np.int32)],255,cv2.LINE_AA,4);o=o*(1-m[...,None]/255.*.85*al)+np.array(col,np.float32)*(m[...,None]/255.*.85*al)
        q=P(sheet(z));m=np.zeros((H,W),np.uint8);cv2.polylines(m,[(q*16).astype(np.int32)],True,255,3,cv2.LINE_AA,4);gl=cv2.GaussianBlur(m,(0,0),7);return o+(m[...,None]*.55+gl[...,None]*.5)*np.array((.95,1.,.86))*al
    if ab>0:
        o=layp(o,B_,P(sheet(zb)),ab*(.90+.10*solid),.95);o=edge(o,zb,ab,(61,255,200) if solid>.5 else (90,90,255) if tapu>.25 else (196,214,170))
    bc=lambda z:(( (BB[0]+BB[2])/2/TWP-.5)*PWs,(1-(BB[1]+BB[3])/2/THP)*PHs,z)
    if tapu>0:      # the tap travels from one button to the other
        a,b=np.array(bc(zf)),np.array(bc(zb));k0=ss(.05,.30,tapu);n=np.array([a+(b-a)*v for v in np.linspace(0,k0,24)]);p=P(n);m=np.zeros((H//2,W//2),np.uint8);cv2.polylines(m,[(p/2*16).astype(np.int32)],False,255,9,cv2.LINE_AA,4);m=cv2.resize(cv2.GaussianBlur(m,(0,0),2),(W,H)).astype(np.float32);e=math.exp(-max(0,tapu-.45)*2.4);beam=(m+1.8*cv2.GaussianBlur(m,(0,0),16))[...,None]*e
    o=layp(o,A,P(sheet(zf)),af,1.);o=edge(o,zf,1.)
    sh=np.zeros((H,W),np.uint8);q=P(sheet(zf));u=.15+.5*((t*.12)%1);l=lambda a,b,v:a+(b-a)*v;cv2.fillPoly(sh,[(np.float32([l(q[0],q[1],u),l(q[0],q[1],u+.20),l(q[3],q[2],u-.12),l(q[3],q[2],u-.32 if u>.32 else 0)])).astype(np.int32)],255,cv2.LINE_AA);o+=cv2.GaussianBlur(sh,(0,0),3)[...,None]*.05      # a streak of studio light
    if tapu>0:
        o+=beam*np.array((.62,.80,1.))
        for z,t0,c in((zf,0,(255,255,255)),(zb,.30,(90,90,255))):
            u=tapu-t0
            if 0<u<.75:
                X,Y,_=bc(z);r=.05+.42*u;p=P([(X+r*math.cos(a),Y+r*math.sin(a),z) for a in np.linspace(0,2*math.pi,60)]);m=np.zeros((H,W),np.uint8);cv2.polylines(m,[(p*16).astype(np.int32)],True,255,6,cv2.LINE_AA,4);o+=(m[...,None]/255.+cv2.GaussianBlur(m,(0,0),9)[...,None]/160.)*np.array(c,np.float32)*(1-u/.75)
    return np.clip(o,0,255).astype(np.uint8)
def cm(n):
    if n not in MON:MON[n]=cv2.cvtColor(np.array(Image.open(f'c_{n}_mon.png').convert('RGB')),cv2.COLOR_RGB2BGR)
    return MON[n]
def ct(n):return tall('c_'+n)
wqs=np.float32(json.load(open('w_side.quad.json'))).mean(0)
def lap6(scr,z,dx,dy,gain=1.2):return shot('w_side',scr,z,wqs[0]+dx,wqs[1]+dy,gain,.08)[0]
FW6=42/36*BH;FF6=60/36*BH;FK6=62/36*BH;Z=lambda n:(n if os.path.exists(n+'.png') else n)
def soft(o,k=.84):m=cv2.cvtColor(cv2.cvtColor(o,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);return cv2.addWeighted(o,k,m,1-k,0)
def tone(o,k):return np.clip(o*(k*(1-.42*np.clip((vy-1240)/300,0,1)))[...,None],0,255).astype(np.uint8)
def frame(i):
    t=i/FPS
    if t<2.35:
        c=.25;k=lifts(t,c,1.25);p=t/2.35;o=tapshot(PR[1 if c<=t<1.45 else 0 if t<c else 2],k,1.05+.16*ss(0,2.35,t)+.012*math.exp(-abs(t-c)*14),-6*p,-20-12*p);o=sunny(o,1.05);o=finish(o,i,.07)
    elif t<4.95:
        u=t-2.35;gn=lambda k:ss(2.62+.17*(k*4%9),2.80+.17*(k*4%9),t);p=u/2.6;s=album(gn,u<.25,ss(4.25,4.42,t));o=shot('m_tab',s,1.0+.11*p,TB[0],TB[1]+20,.93,.08)[0];o=sunny(o,1.05-.10*p);o=finish(o,i,.06)
    elif t<7.0:
        im,iv=g('m_wide');p=(t-4.95)/2.05;o=warp(im,iv,FW6,dx=.016-.032*p,dy=0,dz=.02+.08*p,zoom=1.04+.05*p,breath=.7*math.sin(t*1.7),br=1/2.2);o=sunny(o,.98);o=finish(o,i,.05)
    elif t<8.6:
        iv=g('m_sad')[1];im=blink('m_sad',t,(8.2,));p=(t-7)/1.6;o=warp(im,iv,FF6,dx=-.003+.006*p,dy=0,dz=.004+.014*p,zoom=1.03+.06*p,breath=1.*math.sin(t*1.9),br=1/.82);o=soft(sunny(o,1.08));o=finish(o,i,.07)
    elif t<12.5:
        im,iv=g('w_kface');p=(t-8.6)/3.9;o=warp(im,iv,FK6,dx=.005-.010*p,dy=0,dz=.006+.02*p,zoom=1.02+.09*p,breath=1.1*math.sin(t*1.8),br=1/1.0);o=tone(o,1.10-.06*p);o=finish(o,i,.09)
    elif t<19.25:
        q=ss(13.5,15.6,t);yaw=-.02-.66*q-.05*(t-15)*(t>15)*.35;gap=.02+1.16*q;af=1-.52*ss(13.6,15.2,t);ab=ss(13.4,14.0,t);tu=t-17.15;gn=lambda k:ss(17.65+.11*(k*4%9),17.80+.11*(k*4%9),t);A=PR[1] if 0<tu<.35 else PR[0];B_=album(gn,tu>.30,ss(18.75,18.9,t)) if tu>.25 else AL0
        o=studio(t,yaw,gap,A,B_,af,ab,tu,0,2.10+.62*q-.14*ss(15.6,19.2,t),540,1250);o=finish(o,i,.16)
    elif t<20.1:
        p=(t-19.25)/.85;o=lap6(turn(cm('scan_run'),*SPM,t),1.30+.06*p,30,0);o=finish(o,i,.12)
    elif t<24.5:
        q=ss(22.15,22.95,t);p=(t-20.1)/4.4;k=math.exp(-(t-20.1)*7);ky=ss(23.0,23.2,t);a=ct('scan_bad')
        if ky>0:a=a.copy();cv2.rectangle(a,(56,1288),(1160,1364),tuple(int(v*ky) for v in(70,196,255)),4,cv2.LINE_AA)
        o=macro(a,440+(612-440)*q,590+(1190-590)*q+14*p,1.26+.03*p+.10*k-.36*q+.03*ss(23,24.5,t),t,(8,13,6),.44,.05-.028*q);o=tint(o,1+.5*k);o=cv2.multiply(o,DK,scale=1/255.) if q>.5 else o;o=finish(o,i,.22)
    elif t<26.15:
        u=t-24.5;ky=ss(24.95,25.1,t);a=ct('scan_bad').copy()
        if ky>0:cv2.rectangle(a,(100,2042),(600,2088),tuple(int(v*ky) for v in(61,255,200)),4,cv2.LINE_AA)
        z=ss(24.6,26.1,t);o=macro(a,612-150*z,2010+40*z,.92+.42*z,t,(6,18,12),.44,.022);o=cv2.multiply(o,DK,scale=1/255.);o=tint(o,1.05+.25*math.exp(-abs(t-25.0)*8));o=finish(o,i,.2)
    elif t<27.4:
        p=(t-26.15)/1.25;k=ss(26.42,26.52,t);s=turn(cm('scan_run2'),*SPM,t) if k<1 else None;s=cm('scan_ok') if k==1 else mixw(s,cm('scan_ok'),k);e=ss(26.4,27.4,t);o=lap6(s,1.34+.04*p+.40*e,20-70*e,-10-60*e)
        if k>0:o=np.clip(o+np.array((6,26,16),np.float32)*(k*(.45+.5*math.exp(-(t-26.45)*4)))*GLW,0,255).astype(np.uint8)
        o=finish(o,i,.12)
    elif t<29.3:
        k=ss(27.62,27.80,t);yaw=-.72+.10*(t-27.4)*.5;B_=REF if k==1 else mixw(AL0,REF,k);o=studio(t,yaw,1.18,PR[0],B_,.44,1.,-1,k,2.62-.06*(t-27.4),540,1250);o=tint(o,1+.35*math.exp(-abs(t-27.75)*7));o=finish(o,i,.16)
    elif t<31.0:
        p=(t-29.3)/1.7;gn=lambda k:1-ss(29.45+.10*k,29.62+.10*k,t);o=shot('m_tab',album(gn,0,0,1),1.09-.07*p,TB[0],TB[1]+20,.93,.08)[0];o=sunny(o,1.0+.07*p);o=finish(o,i,.07)
    elif t<33.0:
        c=31.85;k=lifts(t,c,.45) if t>31.2 else 3;p=(t-31)/2;o=tapshot(PR[1 if c<=t<c+.45 else 0 if t<c else 2],k,1.08+.12*p,-6*p,-20-12*p);o=sunny(o,1.07);o=finish(o,i,.07)
    elif t<34.6:
        iv=g('m_smile')[1];im=blink('m_smile',t,(34.05,));p=(t-33)/1.6;o=warp(im,iv,FF6,dx=.003-.006*p,dy=0,dz=.010-.004*p,zoom=1.07-.03*p,breath=1.2*math.sin(t*1.7),br=1/.82);o=soft(sunny(o,1.10));o=finish(o,i,.08)
    else:
        u=t-34.6;pi=Image.new('RGB',(W,H),(4,4,5));d=ImageDraw.Draw(pi);mx=lambda c,a:tuple(int(4+(v-4)*a) for v in c);f=F(HF,90,640)
        for k,(s,a) in enumerate((('One line of code.',.15),('Whole different',1.42),('ending.',1.42))):
            q=ss(a,a+.35,u);d.text((W/2,650+k*110+(36 if k>0 else 0)+(1-q)*18),s,font=f,fill=mx((243,246,244),q),anchor='mm')
        q=ss(2.1,2.5,u)
        if q>0:
            w=F(HF,60,700);n=F(HF,60,400);tw=w.getlength('NEURAVON ')+n.getlength('Scan');x=W/2-(tw+92)/2;d.rounded_rectangle((x,1130,x+68,1198),17,fill=mx((200,255,61),q));cx,cy=x+34,1166;c=mx((11,13,2),q)
            d.arc((cx-22,cy-22,cx+22,cy+22),180,360,fill=c,width=7);d.arc((cx-11,cy-11,cx+11,cy+11),180,360,fill=c,width=6);d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c);d.line((cx,cy,cx+13,cy+16),fill=c,width=7)
            d.text((x+92,1165),'NEURAVON',font=w,fill=mx((243,246,244),q),anchor='lm');d.text((x+92+w.getlength('NEURAVON '),1165),'Scan',font=n,fill=mx((163,171,179),q),anchor='lm');d.text((W/2,1270),'neuravon-scan.vercel.app',font=F(HM,40,450),fill=mx((200,255,61),q),anchor='mm')
        o=finish(cv2.cvtColor(np.array(pi),cv2.COLOR_RGB2BGR),i,.35)
        if t>37.7:o=tint(o,1-ss(37.7,37.97,t))
    return sub(o,t)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(x) for x in sys.argv[2:]];im=[cv2.resize(frame(int(x*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in ts];k=6;rows=[np.hstack((im[a:a+k]+[np.zeros_like(im[0])]*k)[:k]) for a in range(0,len(im),k)];cv2.imwrite('sheet.jpg',np.vstack(rows))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-g','24','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
