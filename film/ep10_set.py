# Film 10 set: a natural history museum at night. A T. rex skeleton, talking guides on stands, moonlight. The night guard: grey cropped hair and beard, navy jumper.
# python3 ep10_set.py <plate> <cam: kiosk|torch|hall|face|phone> <state> <w> <h> <samples> [x0,y0,x1,y1]
#   state: moon | on | day | beam (torch light from the camera) | only<k> (light of stand k alone);  face: cold|smile[_blink|_blinkhalf]
from setb import *
import setb,json,os,sys
from human import person,fabric
from ep04_set import C,N,UP,XR
U='expression/units/caucasian/'
SHAPE=[('macrodetails/african-male-old',.50),('macrodetails/african-male-young',.30),('macrodetails/caucasian-male-young',-.80),('head/head-round',.25)]+[(f'eyes/{s}-eye-{k}-incr',.30) for s in 'lr' for k in('height1','height2','height3')]+[(f'eyes/{s}-eye-scale-incr',.12) for s in 'lr']
OP=lambda v:[(U+'eye-left-opened-up',v),(U+'eye-right-opened-up',v)]
MOOD={'cold':[(U+'eyebrows-left-inner-up',.5),(U+'eyebrows-right-inner-up',.5),(U+'mouth-open',.03)]+OP(.55),'smile':[(U+'mouth-corner-puller',.70),(U+'eyebrows-left-up',.12),(U+'eyebrows-right-up',.12)]+OP(.34)}
for k in list(MOOD):
    for q,w_ in(('_blink',1),('_blinkhalf',.52)):MOOD[k+q]=[(n,w) for n,w in MOOD[k] if 'opened-up' not in n]+[(U+'eye-left-closure',w_),(U+'eye-right-closure',w_)]
KI=[(.66,1.75,-.10),(-1.80,3.5,.30),(1.85,3.95,-.26),(-2.25,5.9,.26),(2.35,6.5,-.24),(-2.65,8.7,.22),(2.75,9.3,-.20)]      # the talking guides: x, y, turn
SW,SH=.58,.68;AMB=(1,.66,.30)
X0,X1,Y0,Y1,ZT=-5.,5.,-5.,15.,7.6
# ---- the skeleton: forward / side / up
HP=Vector((-.10,7.7,0));TH=math.radians(9);FD=Vector((math.sin(TH),-math.cos(TH),0));SD=Vector((math.cos(TH),math.sin(TH),0))
def W3(f,s,u):return HP+FD*f+SD*s+Vector((0,0,u))
def bone(a,b,r,m,k=1.7,k2=None,n=20):      # a long bone with thick ends
    a,b=Vector(a),Vector(b);d=b-a;L=d.length;k2=k2 or k;u=np.linspace(0,1,17);pr=[(0,0)]
    for q in u:e=max(k*math.exp(-(q/.10)**2),k2*math.exp(-((1-q)/.10)**2),1.);pr.append((r*e*(math.sqrt(max(0,1-(1-min(q,1-q)/.05)**2)) if min(q,1-q)<.05 else 1)+1e-4,q*L))
    pr.append((0,L));return lathe(pr,a,m,n,d.to_track_quat('Z','Y').to_euler())
def claw(a,d,L,r,m,drop=.5):
    a=Vector(a);d=Vector(d).normalized();P=[a+d*(L*q)+Vector((0,0,-drop*L*q*q)) for q in np.linspace(0,1,9)];c=D.curves.new('cl','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=4;s=c.splines.new('POLY');s.points.add(8)
    for i,(p,q) in enumerate(zip(s.points,P)):p.co=(*q,1);p.radius=r*(1-i/8)**.7+.0004
    return add(c,'claw',m)
def taper(P,R,m):
    c=D.curves.new('tp','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=4;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=True;s.order_u=4
    for p,q,r in zip(s.points,P,R):p.co=(*q,1);p.radius=r
    return add(c,'rib',m)
UPR=[(0,.18),(.02,.27),(.08,.325),(.18,.36),(.32,.39),(.46,.415),(.56,.44),(.62,.475),(.68,.462),(.75,.485),(.84,.475),(.93,.465),(.98,.43),(.985,.36),(.955,.28),(.96,.18),(.97,.085),(.93,.05),(.87,.07),(.83,.125),(.74,.13),(.62,.105),(.5,.085),(.38,.075),(.25,.088),(.14,.125),(.06,.145)]
LWR=[(.03,.02),(.05,.06),(.10,.055),(.2,.03),(.4,.015),(.58,.03),(.70,.075),(.80,.07),(.90,.03),(.985,.015),(.98,-.03),(.86,-.075),(.70,-.105),(.5,-.10),(.3,-.085),(.15,-.075),(.06,-.045)]
UH=[(.095,.262,.040,.026,-.3),(.285,.235,.026,.022,0),(.43,.255,.088,.072,.1),(.655,.365,.040,.056,0),(.668,.27,.022,.055,.15),(.805,.29,.050,.105,-.1)]
LH=[(.74,-.012,.040,.018,0)]
def skull_part(poly,holes,wf,zoff,M,m,hollow=True,st=.0065):
    import cv2
    xs=np.arange(-.03,1.03,st);zs=np.arange(-.15,.53,st);ys=np.arange(-.27,.27,st);q=8;big=np.zeros((len(zs)*q,len(xs)*q),np.uint8);pts=np.array(poly);pp=[]
    for i in range(len(pts)):      # rounded outline
        a,b,c,d=pts[i-1],pts[i],pts[(i+1)%len(pts)],pts[(i+2)%len(pts)]
        for t in np.linspace(0,1,8,endpoint=False):pp.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    pp=np.array(pp);cv2.fillPoly(big,[np.int32(np.stack([(pp[:,0]-xs[0])/st*q,(pp[:,1]-zs[0])/st*q],1))],255)
    for x,z,a,b,r in holes:cv2.ellipse(big,(int((x-xs[0])/st*q),int((z-zs[0])/st*q)),(int(a/st*q),int(b/st*q)),math.degrees(r),0,360,0,-1)
    sd=(cv2.distanceTransform(255-big,cv2.DIST_L2,5)-cv2.distanceTransform(big,cv2.DIST_L2,5))/q*st;sd=cv2.resize(sd,(len(xs),len(zs)),interpolation=cv2.INTER_AREA).T      # x,z
    X,Y,Z=np.meshgrid(xs,ys,zs,indexing='ij');w=wf(X,Z);P2=sd[:,None,:];side=np.abs(Y)-w;k=.030;a,b=P2+k,side+k;d=np.minimum(np.maximum(a,b),0)+np.hypot(np.maximum(a,0),np.maximum(b,0))-k
    if hollow:inn=np.maximum(P2+.030,np.abs(Y)-(w-.034));inn=np.where((X<.13)|(Z<.19),1,inn);d=np.maximum(d,-inn)
    rn=np.random.default_rng(7);from_=[cv2.GaussianBlur(rn.normal(size=(len(xs),len(zs))).astype(np.float32),(0,0),q_) for q_ in(3,8)];d=d+(from_[0]/from_[0].std()*.0013+from_[1]/from_[1].std()*.0030)[:,None,:]
    v,t,_,_=marching_cubes(d,0,spacing=(st,)*3);v+=np.array([xs[0],ys[0],zs[0]+zoff]);return v,t
def rex(m,tm):
    from mathutils.geometry import interpolate_bezier
    key=[(-5.6,1.55),(-4.4,1.72),(-3.0,2.02),(-1.5,2.34),(0,2.46),(1.1,2.60),(1.95,2.78),(2.45,3.02),(2.78,3.32),(3.06,3.46)];key=np.array(key);tt=np.r_[0,np.cumsum(np.linalg.norm(np.diff(key,axis=0),axis=1))];from scipy.interpolate import CubicSpline;cs=CubicSpline(tt,key);T_=tt[-1];s=0;tail=.0;hip=tt[4];sh=tt[6]
    while s<T_-.02:
        f,u=cs(s);df,du=cs(s,1);tl=max(0,(hip-s)/hip);nk=max(0,(s-sh)/(T_-sh));R=.085*(1-tl)**.75+.012 if tl>0 else .085*(1-.25*nk);L=.155*(1-.30*tl) if tl else .150*(1-.15*nk);d=(FD*df+Vector((0,0,du))).normalized();up=(Vector((0,0,1))-d*d.z).normalized();p=W3(f,0,u);e=d.to_track_quat('Z','Y').to_euler()
        lathe([(0,0),(R*.92,0),(R,.1*L),(R*.72,.45*L),(R*.72,.55*L),(R,.86*L),(R*.9,.94*L),(0,.94*L)],p,m,20,e)
        B=Matrix((SD,d,up)).transposed().to_euler();H=(.30*(1-tl)**1.2+.02) if tl else (.30-.20*nk)
        box((.030*(1-tl)+.008,L*.62,H),p+d*L*.45+up*(R+H*.42),m,.008,B,3)
        if tl<.8:
            for g in(-1,1):box((.16*(1-tl)+.02,L*.34,.022),p+d*L*.5+up*R*.5+SD*g*(R+.06*(1-tl)),m,.007,B,2)
        if .06<tl<.85:claw(p+d*L*.9-up*R,-up-d*.7,.26*(1-tl)+.03,.016*(1-tl)+.004,m,0)
        s+=L
    # ribs
    for i in range(12):
        s_=hip+.55+i*.125;f,u=cs(s_);g=math.sin(math.pi*(.18+.74*i/11));dn=.55+.62*g;wd=.24+.24*g
        for sg in(-1,1):
            P=[W3(f-.0,sg*.05,u+.03),W3(f-.02,sg*wd*.62,u+.05),W3(f-.05,sg*wd*1.05,u-.16*dn),W3(f-.09,sg*wd*1.12,u-.50*dn),W3(f-.10,sg*wd*.95,u-.80*dn),W3(f-.05,sg*wd*.55,u-1.02*dn)];taper(P,[.020,.026,.026,.022,.018,.012],m)
    for i in range(8):      # belly ribs
        f=.75+i*.16;u=1.50+.02*i+.06*(i/7)**2;taper([W3(f-.05,-.24,u+.10),W3(f+.02,-.10,u),W3(f+.04,0,u-.02),W3(f+.02,.10,u),W3(f-.05,.24,u+.10)],[.006,.010,.011,.010,.006],m)
    for sg in(-1,1):
        o=lathe([(math.sin(a),-math.cos(a)) for a in np.linspace(.001,3.1415,26)],W3(.02,sg*.20,2.52),m,40);o.rotation_euler=Matrix((SD,FD,Vector((0,0,1)))).transposed().to_euler();o.scale=(.035,.66,.24)
        bone(W3(.15,sg*.16,2.36),W3(.62,sg*.05,1.30),.045,m,1.5,2.6);bone(W3(-.15,sg*.16,2.36),W3(-.72,sg*.05,1.52),.032,m,1.6,1.3)
        st=.34*sg;hipj=W3(.0,sg*.25,2.30);kn=W3(.52+.25*st,sg*.36,1.42);an=W3(-.16+st,sg*.36,.66);mt=W3(.10+st,sg*.37,.15)
        bone(hipj,kn,.072,m,1.55);bone(kn-FD*.03,an,.052,m,1.75,1.5);bone(kn-FD*.10-Vector((0,0,.04)),an+SD*sg*.07,.020,m,1.5);
        for q in(-1,0,1):
            bone(an+SD*q*.045,mt+SD*q*.075,.030,m,1.5);p0=mt+SD*q*.085
            for j in range(3):p1=p0+(FD*1.+SD*q*.34).normalized()*(.155-.02*j)+Vector((0,0,-.035+.004*j));bone(p0,p1,.027-.003*j,m,1.45);p0=p1
            claw(p0+Vector((0,0,.01)),FD+SD*q*.34,.14,.024,m,.45)
        bone(W3(1.20,sg*.40,2.62),W3(1.92,sg*.26,2.16),.034,m,1.3,2.0);e0=W3(1.92,sg*.28,2.14);e1=W3(1.84,sg*.32,1.84);e2=W3(2.06,sg*.30,1.74);bone(e0,e1,.024,m,1.6);bone(e1,e2,.018,m,1.5)
        for q in(-.5,.5):claw(e2,FD+SD*q*.5+Vector((0,0,-.3)),.14,.013,m,.6)
    # skull: seen from the side it is the outline above, from the front it is narrow with a wide back
    wu=lambda X,Z:np.interp(X,[0,.06,.2,.4,.55,.68,.8,.9,1.],[.030,.066,.082,.100,.125,.190,.225,.225,.18])*(1-.42*np.clip((Z-.32)/.14,0,1)*np.clip((.66-X)/.1,0,1)-.20*np.clip((Z-.38)/.1,0,1)-.42*np.clip((.20-Z)/.12,0,1)*np.clip((X-.58)/.08,0,1)*np.clip((.99-X)/.05,0,1))
    wl=lambda X,Z:np.interp(X,[0,.06,.2,.4,.6,.8,1.],[.028,.058,.074,.092,.125,.19,.20])
    L=1.38;pit=math.radians(13);jaw=math.radians(17);O=W3(2.98,0,3.24);ax=(FD*math.cos(pit)-Vector((0,0,1))*math.sin(pit)).normalized();az=SD.cross(ax).normalized();az=az if az.z>0 else -az
    TW=lambda v:O+ax*float((1-v[0])*L)+SD*float(v[1]*L)+az*float(v[2]*L)
    def jawrot(v):x,z=v[0]-.94,v[2]-.045;c,s=math.cos(jaw),math.sin(jaw);return (.94+x*c-(-z)*s*-1*-1,v[1],.045+z*c+x*s) if 0 else (.94+x*c+z*s*-1,v[1],.045+x*s+z*c)
    for poly,h,wf,rot,hol in((UPR,UH,wu,0,True),(LWR,LH,wl,1,True)):
        v,t=skull_part(poly,h,wf,0,None,m,hol);v=[TW(jawrot(p) if rot else p) for p in v];me=D.meshes.new('skull');me.from_pydata([tuple(p) for p in v],[],t.tolist());me.update();me.polygons.foreach_set('use_smooth',[True]*len(t));o=add(me,'skull',m);z=o.modifiers.new('s','SMOOTH');z.factor=.5;z.iterations=3
    v,t=skull_part([(.14,.17),(.3,.33),(.5,.37),(.7,.43),(.9,.42),(.92,.2),(.8,.15),(.5,.13)],[],lambda X,Z:0*X+.012,0,None,m,False,.012);me=D.meshes.new('core');me.from_pydata([tuple(TW(p)) for p in v],[],t.tolist());me.update();add(me,'core',mat('core',(.012,.009,.006),1))
    for sg in(-1,1):bone(TW((.945,sg*.19,.10)),TW((.94,sg*.185,.02)),.030*L,m,1.3)
    rr=random.Random(12)
    for sg in(-1,1):
        for i in range(13):
            x=.045+i*.043;zb=np.interp(x,[.04,.06,.14,.25,.38,.5,.62],[.15,.145,.125,.088,.075,.085,.105])+.022;y=sg*(float(wu(np.array(x),np.array(.1)))-.018);ln=(.050+.060*math.sin(math.pi*min(1,(i+1.5)/11)))*rr.uniform(.75,1.12);a=TW((x,y,zb));b=TW((x+.02,y*1.0,zb-1));claw(a,b-a,ln*L,.0155*L*rr.uniform(.85,1.05),tm,0)
        for i in range(12):
            x=.06+i*.040;zb=np.interp(x,[.05,.10,.2,.4,.58],[.06,.055,.03,.015,.03])-.015;y=sg*(float(wl(np.array(x),np.array(0.)))-.018);ln=(.045+.030*math.sin(math.pi*(i+1)/13))*rr.uniform(.75,1.1);a=TW(jawrot((x,y,zb)));b=TW(jawrot((x+.10,y,zb+1)));claw(a,b-a,ln*L,.0125*L,tm,0)
def museum(cam,state):
    day=state.startswith('day') or state.startswith('smile');only=int(state[4:]) if state.startswith('only') else None;moon=only is None
    wall=mat('wall',(.085,.115,.115),.85,bump=.08,bs=14);trim=mat('trim',(.20,.19,.165),.6,bump=.05,bs=9);fl=mat('fl',(.10,.10,.098),.13,bump=.03,bs=3);blk=mat('blk',(.016,.017,.019),.35);br=mat('br',(.55,.36,.14),.28,1);bn=mat('bone',(.30,.205,.115),.55,bump=.55,bs=24);te=mat('teeth',(.40,.30,.18),.30,bump=.2,bs=60);pl=mat('pl',(.045,.046,.048),.5);rope=mat('rope',(.16,.012,.016),.8,sheen=.4)
    box((X1-X0,Y1-Y0,.05),(0,(Y0+Y1)/2,-.025),fl,0)
    jn=mat('jn',(.03,.03,.03),.5)
    for i in range(1,10):box((.008,Y1-Y0,.002),(X0+i*1.0,(Y0+Y1)/2,.0003),jn,0)
    for i in range(1,20):box((X1-X0,.008,.002),(0,Y0+i,.0003),jn,0)
    box((X1-X0+1,Y1-Y0+1,.1),(0,(Y0+Y1)/2,ZT+.05),wall,0)
    for y in np.arange(Y0+1,Y1,2.5):box((X1-X0,.22,.28),(0,y,ZT-.14),trim,.01)
    # left wall: tall windows the moon comes through; right wall: pilasters and glass cases
    wy=[-2.75,-.25,2.25,4.75,7.25,9.75,12.25];hw,z0,z1=.72,1.25,6.1;ed=[Y0]+[q for y in wy for q in(y-hw,y+hw)]+[Y1]
    for a,b in zip(ed[::2],ed[1::2]):box((.3,b-a,ZT),(X0-.15,(a+b)/2,ZT/2),wall,0)
    for y in wy:
        box((.3,2*hw,z0),(X0-.15,y,z0/2),wall,0);box((.3,2*hw,ZT-z1),(X0-.15,y,(ZT+z1)/2),wall,0);box((.14,2*hw+.16,.07),(X0+.02,y,z0),trim,.008)
        for q in(-hw,0,hw):box((.06,.05,z1-z0),(X0-.1,y+q,(z0+z1)/2),trim,0)
        for z in np.linspace(z0,z1,6):box((.06,2*hw,.045),(X0-.1,y,z),trim,0)
    for s,x in((1,X1),):
        box((.3,Y1-Y0,ZT),(x+.15,(Y0+Y1)/2,ZT/2),wall,0)
        for y in np.arange(Y0+1,Y1,2.5):
            box((.16,.42,ZT),(x-.06,y,ZT/2),trim,.015);box((.22,.56,.35),(x-.08,y,.175),trim,.02)
        for y in np.arange(Y0+2.25,Y1,2.5):box((.35,1.5,.9),(x-.18,y,.45),pl,.01);box((.05,1.35,1.4),(x-.03,y,1.9),mat(f'cs{y}',(.10,.085,.05),.8),.01);[lathe([(.11*math.sin(a)*(1+.1*math.cos(6*a)),.05*math.cos(a)) for a in np.linspace(.01,3.13,14)],(x-.08,y-.4+.4*j,1.6+.4*((j+int(y))%2)),bn,24,(0,math.pi/2,0)) for j in range(3)]
    for y in np.arange(Y0+1,Y1,2.5):box((.12,.42,ZT),(X0+.04,y,ZT/2),trim,.015)
    # end wall: one huge window behind the animal
    a,b,c,d=-2.1,2.1,1.5,6.7
    for q in((X0,a),(b,X1)):box((q[1]-q[0],.3,ZT),((q[0]+q[1])/2,Y1+.15,ZT/2),wall,0)
    box((b-a,.3,c),(0,Y1+.15,c/2),wall,0);box((b-a,.3,ZT-d),(0,Y1+.15,(ZT+d)/2),wall,0)
    for x in np.linspace(a,b,6):box((.06,.08,d-c),(x,Y1+.06,(c+d)/2),trim,0)
    for z in np.linspace(c,d,6):box((b-a,.08,.055),(0,Y1+.06,z),trim,0)
    sky=quad(40,24,(0,Y1+9,6),mat('sky',(0,0,0),1,emit=(.16,.30,.58) if not day else (1,.80,.60),es=(.50 if moon else 0) if not day else 1.5),(math.pi/2,0,0));sky.visible_shadow=False
    sk2=quad(50,24,(X0-9,4,6),mat('sky2',(0,0,0),1,emit=(.16,.30,.58) if not day else (1,.84,.66),es=(.45 if moon else 0) if not day else 1.5),(math.pi/2,0,math.pi/2));sk2.visible_shadow=False
    # plinth, rope, skeleton on two steel posts
    P0=W3(-.6,0,0);o=box((2.3,8.0,.16),(P0.x,P0.y,.08),pl,.02);o.rotation_euler=(0,0,TH);o=box((2.24,7.94,.01),(P0.x,P0.y,.165),mat('sand',(.17,.13,.085),.95,bump=.8,bs=40),.004);o.rotation_euler=(0,0,TH)
    rex(bn,te)
    for f,u in((.35,2.45),(2.0,2.72),(-2.6,2.05)):tube([tuple(W3(f,0,.16)),tuple(W3(f,0,u))],.018,blk)
    pq=[W3(3.75,1.45,0),W3(2.0,1.55,0),W3(0,1.55,0),W3(-2,1.55,0)];pr=[W3(3.75,-1.45,0),W3(2.0,-1.55,0),W3(0,-1.55,0),W3(-2,-1.55,0)]
    for L_ in(pq,pr,[pq[0],pr[0]]):
        for p in L_:lathe([(0,0),(.15,0),(.15,.015),(.03,.035),(.019,.05),(.019,.92),(.032,.93),(.032,.955),(.015,.97),(0,.985)],p,br,28)
        for p,q in zip(L_,L_[1:]):tube([tuple(p.lerp(q,t)+Vector((0,0,.88-.26*4*t*(1-t)))) for t in np.linspace(0,1,17)],.019,rope)
    # the guides
    for k,(x,y,rz) in enumerate(KI):
        R=Matrix.Rotation(rz,3,'Z');c=Vector((x,y,0));cs_=mat(f'cs_{k}',(.030,.034,.036),.32);box((SW+.09,.075,1.72),c+Vector((0,0,.86)),cs_,.022,(0,0,rz),5);box((SW+.20,.42,.025),c+Vector((0,0,.0125)),cs_,.008,(0,0,rz));box((SW+.10,.080,.012),c+Vector((0,0,.80)),br,.002,(0,0,rz))
        for j in range(7):box((.05,.004,.006),c+R@Vector((-.21+.07*j,-.0395,.70)),blk,.001,(0,0,rz))
        lit=(state=='on' and (cam!='kiosk' or k==0)) or (state.startswith('cold') and k in(1,2,3,4,5,6)) or (cam=='phone') or only==k;lit=lit and not day or (day and k==0 and cam=='kiosk')
        q=quad(SW,SH,c+R@Vector((0,-.0395,1.27)),mat(f'scr{k}',(.006,.006,.007),.10,emit=AMB if lit else None,es=(2.3 if not day else .5) if lit else 0),(math.pi/2,0,rz));q.name=f'screen{k}';q.pass_index=7+k
        if lit and not day:
            a_=area(c+R@Vector((0,-.07,1.27)),(math.pi/2,0,rz),SW,AMB,13,SH)
            l=D.lights.new('lp','POINT');l.energy=9;l.color=AMB;l.shadow_soft_size=.25;o=D.objects.new('lp',l);bpy.context.collection.objects.link(o);o.location=c+R@Vector((.0,-.35,1.95))
    if day:
        world((.55,.60,.66),.30);l=D.lights.new('sun','SUN');l.energy=4.2;l.angle=.012;l.color=(1,.80,.56);o=D.objects.new('sun',l);bpy.context.collection.objects.link(o);o.rotation_euler=(0,math.radians(-58),math.radians(14));area((0,4,7.2),(0,0,0),6,(.95,.95,1),260 if cam!='face' else 90,14);area((-.2,-3,3.5),(math.radians(60),0,0),2.5,(1,.93,.85),90 if cam!='face' else 12)
    elif moon:
        world((.020,.034,.070),1.0);l=D.lights.new('sun','SUN');l.energy=1.15;l.angle=.01;l.color=(.50,.68,1);o=D.objects.new('sun',l);bpy.context.collection.objects.link(o);o.rotation_euler=(0,math.radians(-52),math.radians(16))
        area((0,Y1-.3,4.1),(math.radians(-90),0,0),3.8,(.42,.60,1),230,4.8);area((X0+.3,4,3.8),(0,math.radians(-90),0),4.4,(.42,.60,1),190,9)
    else:world((0,0,0),0)
GM={'hall':Matrix.Translation((-.50,.50,.36)),'face':Matrix.Translation((.30,.35,.36))@Matrix.Rotation(math.pi,4,'Z'),'phone':Matrix.Translation((-.55,-.9,.36))}
def guard(cam,state):
    a=set(D.objects);kw=dict(beard=True,beardlen=.008,phones_=False,hooded=False,hair=(.125,.118,.112),hairlen=.17,skin=(.215,.108,.060),hood=(.016,.025,.055),targets=SHAPE+MOOD[state if state in MOOD else 'cold'])
    if cam=='hall':
        person(look=(.5,4.,2.5),lean=1,hands=((-.285,-.30,.50),(.245,-.02,.70)),cache='grd_h',stand=2,**kw)
        for sx in(-1,1):box((.098,.27,.085),(sx*.105,-.33,-.315),mat(f'sh_{sx}',(.012,.012,.012),.35),.035,(0,0,-sx*.1),5)
        o=lathe([(0,0),(.015,0),(.0155,.12),(.022,.145),(.024,.175),(.020,.175),(0,.168)],(.235,.015,.665),D.materials['blk'],28);d=Vector((.10,1,.16)).normalized();o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        if state in('moon','on'):l=D.lights.new('tl','SPOT');l.energy=700;l.spot_size=math.radians(15);l.spot_blend=.55;l.color=(1,.95,.84);l.shadow_soft_size=.02;o=D.objects.new('tl',l);bpy.context.collection.objects.link(o);o.location=Vector((.235,.015,.665))+d*.19;o.rotation_euler=(Vector((.55,4.9,2.15))-o.location).to_track_quat('-Z','Y').to_euler()
    else:
        sm=state.startswith('smile');look_=tuple(C+Vector((-.02,0,.17 if cam=='face' else 0))) if not sm else (-.30,1.5,1.24);e=Matrix((XR,UP,N)).transposed().to_euler();box((.0762,.158,.0085),C,D.materials['blk'],.0038,e,5);p=quad(.0708,.1528,C+N*.0047,mat('pscr',(.004,.004,.005),.10),e);p.name='phone_screen';p.pass_index=7
        person(look=look_,lean=3,grip=(C,UP,N),cache='grd',**kw);
        if cam=='face':
            if not sm:area(C+N*.012,e,.07,(.78,.86,1),1.3,.14);area((-.85,.55,1.45),(math.radians(-62),0,math.radians(-122)+math.pi/2),.5,AMB,9);area((.75,-.55,1.75),(math.radians(-60),0,math.radians(125)),.5,(.42,.62,1),12);area((-.05,.62,1.25),(math.radians(-90),0,0),.10,(1,.93,.85),.5)
            else:area((-1.0,.6,1.7),(math.radians(-55),0,math.radians(-58)),.9,(1,.80,.58),15);area((.6,.9,1.5),(math.radians(-70),0,math.radians(35)),.8,(.85,.92,1),5)
        else:area(C+N*.012,e,.065,(.82,.88,1),.08,.14);area((.5,-.6,1.7),(math.radians(20),math.radians(20),0),.5,AMB,6);area((-.7,.1,1.5),(0,math.radians(-60),0),.5,(.42,.62,1),8)
    bpy.context.view_layer.update();M=GM[cam]
    for o in set(D.objects)-a:o.matrix_world=M@o.matrix_world
    s=bpy.context.scene
    for k in('eye_l','eye_r'):s[k]=[float(q) for q in M@Vector(s[k])]
CAM={'kiosk':((.20,-.42,1.16),(.545,1.75,1.27),31,4.),'torch':((-1.30,-.20,1.55),(.38,3.9,2.72),34,4.),'hall':((-.10,-3.55,2.55),(.03,3.,1.86),33,4.),'face':((-.27,.50,1.075),(.010,-.20,1.150),58,2.8),'phone':(tuple(C+N*.37+UP*.012),tuple(C-UP*.022),50,3.2)}
if __name__=='__main__':
    import time;t=time.time();name,cam,state,w,h,spp=sys.argv[1:7];w,h=int(w),int(h)
    reset(w,h,int(spp));museum(cam,state);l,a,le,f=CAM[cam];s=bpy.context.scene;L=Vector(l);A=Vector(a)
    if cam in GM:guard(cam,state)
    if cam in('face','phone'):L=GM[cam]@L;A=GM[cam]@A
    bpy.context.view_layer.update();o=D.objects.get('phone_screen')
    if cam=='kiosk':fd=2.35
    elif cam=='torch':fd=4.6
    elif cam=='hall':fd=5.2
    elif cam=='phone':fd=(GM[cam]@C-L).length
    else:e=max((s['eye_l'],s['eye_r']),key=lambda q:-(Vector(q)-L).length);fd=(Vector(e)-L).length*.985
    look(L,A,le,f,fd);bpy.context.view_layer.update()
    if state=='beam':
        l_=D.lights.new('tl','SPOT');l_.energy=900;l_.spot_size=math.radians(75);l_.spot_blend=.3;l_.color=(1,.94,.82);l_.shadow_soft_size=.015;o_=D.objects.new('tl',l_);bpy.context.collection.objects.link(o_);o_.location=L+Vector((.28,.05,-.30));o_.rotation_euler=(A-L).to_track_quat('-Z','Y').to_euler()
    from bpy_extras.object_utils import world_to_camera_view as wc
    Q=lambda ob:[[wc(s,s.camera,ob.matrix_world@v.co).x*1152,(1-wc(s,s.camera,ob.matrix_world@v.co).y)*2048] for v in ob.data.vertices]
    if o:json.dump(Q(o),open(f'{name}.quad.json','w'))
    json.dump([Q(D.objects[f'screen{k}']) for k in range(len(KI))],open(f'{name}.scr.json','w'))
    print('built',round(time.time()-t));r=s.render;bd=None
    if 'blink' in state:e=[wc(s,s.camera,Vector(s[k])) for k in('eye_l','eye_r')];bd=(min(q.x for q in e)-.09,min(q.y for q in e)-.035,max(q.x for q in e)+.09,max(q.y for q in e)+.045)
    if len(sys.argv)>7:bd=[float(x) for x in sys.argv[7].split(',')]
    if bd:r.use_border=True;r.use_crop_to_border=False;r.border_min_x=max(0,bd[0]);r.border_min_y=max(0,bd[1]);r.border_max_x=min(1,bd[2]);r.border_max_y=min(1,bd[3]);json.dump([r.border_min_x,1-r.border_max_y,r.border_max_x,1-r.border_min_y],open(f'{name}.box.json','w'))
    render(f'/home/claude/movie/{name}.png');print(name,'done',round(time.time()-t),'s')
    if w>1000 and not bd:
        s.cycles.use_denoising=False;s.cycles.samples=1;s.cycles.max_bounces=0;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;s.camera.data.dof.use_dof=False;im=s.render.image_settings
        try:im.media_type='MULTI_LAYER_IMAGE'
        except Exception as e:print(e)
        im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True);import OpenEXR;ch={}
        for p in OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True).parts:ch.update(p.channels)
        g=lambda f:np.array(ch[[c for c in ch if f(c)][0]].pixels,np.float32);z=g(lambda c:'epth' in c or c.endswith('.Z') or c.endswith('.V'));np.save(f'zz_{name}.npy',z);i=[c for c in ch if 'ndex' in c];ix=np.array(ch[i[0]].pixels,np.float32).astype(np.uint8);np.save(f'mm_{name}.npy',(ix==7).astype(np.uint8) if cam=='phone' else ix)
