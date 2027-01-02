# Film 11 set: a small bakery at four in the morning, far too many eggs. The baker: short black curls, cream sweater, rust apron.
# python3 ep11_set.py <plate> <cam: roll|floor|wide|face|phone|shop> <state> <w> <h> <samples> [x0,y0,x1,y1]
#   roll: empty | hand ; then 7th argument seq=<json of frames> renders the moving egg;   wide, face: cold|smile[_blink|_blinkhalf];   phone: night|day;   shop: man|gone
from setb import *
import setb,json,os,sys
from human import person,fabric
from ep04_set import C,N,UP,XR,glassmat
from ep09_set import apron
U='expression/units/caucasian/'
BODY=[('neck/neck-scale-horiz-decr',.4),('neck/neck-scale-depth-decr',.3),('torso/torso-scale-horiz-decr',.4)]+[(f'armslegs/{s}-{p}arm-scale-{a}-decr',.5) for s in 'lr' for p in('upper','lower') for a in('horiz','depth')]
SHAPE=[('macrodetails/african-female-young',.78),('macrodetails/african-female-old',.14),('macrodetails/caucasian-female-young',-.62),('macrodetails/caucasian-female-old',-.30),('head/head-round',.20)]+[(f'eyes/{s}-eye-scale-incr',.14) for s in 'lr']+BODY
OP=lambda v:[(U+'eye-left-opened-up',v),(U+'eye-right-opened-up',v)]
MOOD={'cold':[(U+'eyebrows-left-inner-up',.55),(U+'eyebrows-right-inner-up',.55),(U+'mouth-open',.05)]+OP(.5),'smile':[(U+'mouth-corner-puller',.84),(U+'eyebrows-left-up',.14),(U+'eyebrows-right-up',.14)]+OP(.34)}
for k in list(MOOD):
    for q,w_ in(('_blink',1),('_blinkhalf',.52)):MOOD[k+q]=[(n,w) for n,w in MOOD[k] if 'opened-up' not in n]+[(U+'eye-left-closure',w_),(U+'eye-right-closure',w_)]
DZ=.753;BY=-2.0;ER,EL=.0222,.0290      # counter height, back wall, egg radius and half length
EX=.168      # the egg rolls along this line
def nodes(m):return m.node_tree,m.node_tree.nodes,m.node_tree.nodes['Principled BSDF']
def tile(name,col,grout,sx=.20,sy=.075,rough=.16):      # glazed wall tiles
    m=mat(name,col,rough);nt,n,p=nodes(m);co=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');c=n.new('ShaderNodeCombineXYZ');b=n.new('ShaderNodeTexBrick');b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=sx;b.inputs['Row Height'].default_value=sy;b.inputs['Mortar Size'].default_value=.0022;b.inputs['Mortar Smooth'].default_value=.3;b.inputs['Color1'].default_value=(*col,1);b.inputs['Color2'].default_value=(*[q*.82 for q in col],1);b.inputs['Mortar'].default_value=(*grout,1)
    nt.links.new(co.outputs['Object'],s.inputs[0]);nt.links.new(s.outputs[0],c.inputs[0]);nt.links.new(s.outputs[2],c.inputs[1]);nt.links.new(c.outputs[0],b.inputs['Vector']);nt.links.new(b.outputs['Color'],p.inputs['Base Color']);u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=.6;u.inputs['Distance'].default_value=.002;u.invert=True;nt.links.new(b.outputs['Fac'],u.inputs['Height']);nt.links.new(u.outputs[0],p.inputs['Normal']);return m
def floured(name,col,lo=.52,hi=.70,sc=7,rough=.42):      # wood or stone with flour on it
    m=mat(name,col,rough);nt,n,p=nodes(m);co=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=sc;a.inputs['Detail'].default_value=9;a.inputs['Roughness'].default_value=.68;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=lo;r.color_ramp.elements[0].color=(0,0,0,1);r.color_ramp.elements[1].position=hi;r.color_ramp.elements[1].color=(.75,.75,.75,1)
    w=n.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=5;w.inputs['Detail'].default_value=6;mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,9,9);wr=n.new('ShaderNodeValToRGB');wr.color_ramp.elements[0].position=.3;wr.color_ramp.elements[0].color=(*[q*.62 for q in col],1);wr.color_ramp.elements[1].position=.7;wr.color_ramp.elements[1].color=(*[q*1.2 for q in col],1)
    x=n.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(.72,.68,.61,1);nt.links.new(co.outputs['Object'],a.inputs['Vector']);nt.links.new(co.outputs['Object'],mp.inputs['Vector']);nt.links.new(mp.outputs[0],w.inputs['Vector']);nt.links.new(w.outputs[0],wr.inputs[0]);nt.links.new(wr.outputs[0],x.inputs[6]);nt.links.new(a.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],x.inputs[0]);nt.links.new(x.outputs[2],p.inputs['Base Color']);return m
def eggmat(name,col=(.66,.40,.235)):
    m=mat(name,col,.40);nt,n,p=nodes(m);p.inputs['Subsurface Weight'].default_value=.15;p.inputs['Subsurface Radius'].default_value=(1,.5,.3);p.inputs['Subsurface Scale'].default_value=.004;co=n.new('ShaderNodeTexCoord');oi=n.new('ShaderNodeObjectInfo');a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=150;a.inputs['Detail'].default_value=3;r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.30;e[0].color=(*[q*.40 for q in col],1);e[1].position=.40;e[1].color=(*col,1)
    nt.links.new(co.outputs['Object'],a.inputs['Vector']);nt.links.new(a.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],p.inputs['Base Color']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.0008;nt.links.new(a.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal']);return m
def eggpts(n=18,m=24):      # long axis z, one end blunter
    v=[];f=[]
    for i in range(n+1):
        a=math.pi*i/n;z=-math.cos(a);r=math.sin(a)*(1-.13*z)
        for j in range(m):v.append((ER*r*math.cos(2*math.pi*j/m),ER*r*math.sin(2*math.pi*j/m),EL*z))
    f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)];return v,f
TP=.0475;TH=.058;TR={}
def traymesh(pulp,egg,full=True,miss=()):      # 6 x 5 eggs on grey pulp, one mesh shared by every tray
    nx,ny=6,5;q=8;W_,H_=nx*TP,ny*TP;v=[];f=[];mi=[]
    NX,NY=nx*q+1,ny*q+1
    for j in range(NY):
        for i in range(NX):
            x,y=i/q,j/q;ed=min(x,nx-x,y,ny-y);z=.021-.017*math.cos(2*math.pi*(x-.5))*.5-.017*math.cos(2*math.pi*(y-.5))*.5;z=z if ed>.04 else .012;v.append((x*TP-W_/2,y*TP-H_/2,z))
    f=[(j*NX+i,j*NX+i+1,(j+1)*NX+i+1,(j+1)*NX+i) for j in range(NY-1) for i in range(NX-1)];mi=[0]*len(f);ev,ef=eggpts(12,16);rr=random.Random(len(miss)+3)
    for a in range(nx):
        for b in range(ny):
            if (a,b) in miss or not full:continue
            k=len(v);t=rr.uniform(0,6.28);ti=rr.uniform(0,.12);M=Matrix.Translation(((a+.5)*TP-W_/2,(b+.5)*TP-H_/2,.0365))@Matrix.Rotation(t,4,'Z')@Matrix.Rotation(ti,4,'X')@(Matrix.Rotation(math.pi,4,'X') if rr.random()<.25 else Matrix.Identity(4));v+=[tuple(M@Vector(p)) for p in ev];f+=[tuple(k+i for i in g) for g in ef];mi+=[1]*len(ef)
    me=D.meshes.new('tray');me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(pulp);me.materials.append(egg);me.polygons.foreach_set('material_index',mi);return me
def stack(x,y,z,n,rz=0,top=None,seed=1):
    rr=random.Random(seed*7+n)
    for k in range(n):
        me=TR['full'] if not(top and k==n-1) else TR[top];o=D.objects.new('tray',me);bpy.context.collection.objects.link(o);o.location=(x+rr.uniform(-.006,.006),y+rr.uniform(-.006,.006),z+k*TH);o.rotation_euler=(0,0,rz+rr.uniform(-.025,.025)+(math.pi/2 if k%2 and 0 else 0))
def loaf(loc,L,w,h,m,rz=0,cuts=3,fl=None):      # slanted cuts, open and pale inside
    n,k=72,40;v=[];g=[];r=random.Random(int(loc[0]*991+loc[1]*77))
    for i in range(n+1):
        u=i/n*2-1;e=max(0,1-abs(u)**3.2)**.5
        for j in range(k):
            a=2*math.pi*j/k;c,s=math.cos(a),math.sin(a);R=e*(1+.025*math.sin(u*9+a*2+loc[0]*9));z=s*(h if s>0 else h*.35)*R;q=0
            if s>.15:
                for t in range(cuts):q+=math.exp(-(((u*L/2)-(-L/2+L*(t+1)/(cuts+1))-c*w*.55)/.0085)**2)*min(1,(s-.15)*3)
            v.append((u*L/2,c*w*R,z*(1-.20*q)+h*.35));g.append(min(1,q))
    f=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n) for j in range(k)];me=D.meshes.new('loaf');me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f));at=me.attributes.new('cut','FLOAT','POINT');at.data.foreach_set('value',np.array(g,np.float32));return add(me,'loaf',m,loc,(0,0,rz))
def crust(name,col,lo=.56,hi=.80):
    m=floured(name,col,lo,hi,16,.55);nt,n,p=nodes(m);src=p.inputs['Base Color'].links[0].from_socket;a=n.new('ShaderNodeAttribute');a.attribute_name='cut';x=n.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(.66,.40,.17,1);nt.links.new(a.outputs['Fac'],x.inputs[0]);nt.links.new(src,x.inputs[6]);nt.links.new(x.outputs[2],p.inputs['Base Color']);return m
def base():
    TR.clear();pu=mat('pulp',(.27,.255,.235),.95,bump=.5,bs=220);eg=eggmat('egg');TR['full']=traymesh(pu,eg);TR['gap']=traymesh(pu,eg,True,((3,0),));TR['few']=traymesh(pu,eg,True,((0,0),(1,0),(2,0),(3,0),(4,0),(1,1),(2,1)))
def kitchen(cam,state):
    day=state.startswith('smile') or state in('hand','day');rr=random.Random(6);base()
    wt=tile('wt',(.46,.47,.44),(.20,.20,.19));gt=tile('gt',(.035,.115,.095),(.10,.11,.10));blk=mat('blk',(.014,.014,.016),.35);st=mat('st',(.36,.36,.37),.33,.95);wood=floured('wood',(.205,.098,.044),.56,.74);wd=mat('wd',(.16,.080,.038),.5,bump=.1,bs=9);br=mat('br',(.62,.40,.15),.28,1);wh=mat('wh',(.62,.58,.52),.6)
    fl=tile('fl',(.11,.115,.115),(.04,.04,.04),.30,.30,.25)
    o=box((6,.06,6),(0,0,0),fl,0);o.rotation_euler=(math.pi/2,0,0);o.location=(0,.8,-.03)
    box((6,6,.05),(0,.8,2.75),mat('ce',(.28,.27,.25),.9),0)
    WX0,WX1,WZ0,WZ1=.42,1.18,1.14,2.02      # window
    for a,b,c,d in((-3,WX0,0,2.8),(WX1,3,0,2.8),(WX0,WX1,0,WZ0),(WX0,WX1,WZ1,2.8)):
        if c<1.02:box((b-a,.05,min(d,1.02)-c),((a+b)/2,BY-.025,(min(d,1.02)+c)/2),gt,0)
        if d>1.02:z=max(c,1.02);box((b-a,.05,d-z),((a+b)/2,BY-.025,(d+z)/2),wt,0)
    for s in(-1,1):box((.05,6,2.8),(s*2.3,.8,1.4),wh,0)
    fr=mat('fr',(.05,.06,.06),.4)
    for x in(WX0,(WX0+WX1)/2,WX1):box((.045,.07,WZ1-WZ0+.045),(x,BY,(WZ0+WZ1)/2),fr,.004)
    for z in(WZ0,WZ1,1.72):box((WX1-WX0+.04,.07,.045),((WX0+WX1)/2,BY,z),fr,.004)
    sk=quad(14,8,(0,BY-7,3),mat('sky',(0,0,0),1,emit=(.10,.20,.48) if not day else (1,.66,.42),es=.65 if not day else 2.0),(math.pi/2,0,math.pi));sk.visible_shadow=False
    for i in range(7):box((1.5,1,rr.uniform(1.5,2.7)),(-2+i*1.5,BY-5.5,.6),mat(f'hs{i}',(.02,.028,.045) if not day else (.16,.12,.11),.9),0);[quad(.14,.2,(-2.4+i*1.5+.35*j,BY-4.95,1.25+.3*(j%2)),mat(f'hw{i}{j}',(0,0,0),1,emit=(1,.6,.25),es=5 if rr.random()<.4 else .05),(math.pi/2,0,math.pi)) for j in range(3)]
    # deck oven, its window full of fire light
    ox=-.92;box((1.30,.80,1.92),(ox,BY+.42,.96),st,.012);box((1.24,.03,.05),(ox,BY+.835,1.88),blk,.004)
    for k,z in enumerate((.62,1.12,1.58)):
        box((1.12,.03,.34),(ox,BY+.83,z),blk,.008);q=quad(.92,.17,(ox,BY+.848,z+.01),mat(f'ov{k}',(0,0,0),.3,emit=(1,.30,.055),es=(9,11,7)[k]),(math.pi/2,0,math.pi));tube([(ox-.48,BY+.90,z-.13),(ox+.48,BY+.90,z-.13)],.012,st);[tube([(ox+s*.46,BY+.84,z-.13),(ox+s*.46,BY+.90,z-.13)],.008,st) for s in(-1,1)]
        area((ox,BY+.87,z),(math.radians(-90),0,math.pi),.9,(1,.36,.09),(9,15,9)[k]*(.8 if day else 1),.18)
        cr=crust(f'cr{k}',(.34,.14,.045))
    # shelf with bread, right of the window and above
    for z in(1.22,1.60):
        box((.80,.30,.03),(1.72,BY+.16,z),wd,.004);[loaf((1.44+i*.19,BY+.17,z+.015),.26,.065,.085,D.materials['cr0'],math.pi/2+rr.uniform(-.1,.1)) for i in range(4)]
    box((.9,.30,.03),(.78,BY+.17,WZ0-.09),wd,.004)
    # the counter
    box((2.7,.70,.045),(0,.35,DZ-.0225),wood,.007);box((2.6,.60,.70),(0,.36,.35),gt if cam!='roll' else mat('cf',(.055,.10,.088),.5,bump=.05,bs=9),.004)
    # eggs, eggs, eggs
    for i,(x,y,n,a) in enumerate(((.62,-.95,22,.1),(1.02,-1.02,24,-.08),(1.40,-.90,20,.12),(.34,-1.30,19,.05),(.80,-1.42,16,-.1),(-.62,-.98,20,-.12),(-1.0,-.92,23,.08),(-1.42,-.95,21,-.05),(-.34,-1.02,13,.15))):stack(x,y,0,n,a,None,i+1)
    if cam in('wide','face'):
        for i,(x,y,n,a) in enumerate(((-.56,.36,9,.10),(-.90,.30,12,-.06),(.60,.38,7,-.12),(.93,.32,11,.07),(-.50,.08,3,.3) if 0 else (1.28,.3,9,0),(-1.28,.32,10,0))):stack(x,y,DZ,n,a,'gap' if i==2 else None,i+20)
    if cam=='roll':
        for i,(x,y,n,a) in enumerate(((-.30,.52,5,.10),(-.66,.45,8,-.06),(-.66,.12,6,-.06),(-1.0,.30,10,.1),(.20,.86,0,0))):stack(x,y,DZ,n,a,'few' if i==0 else None,i+20)
        stack(EX+.02,.60,DZ,1,.05,'few',40)
    if cam=='phone':
        stack(.02,.50,DZ,5,.04,'gap',50);stack(-.33,.56,DZ,7,-.07,None,51);stack(.37,.58,DZ,6,.1,None,52)
    # lamps over the counter
    for x in(-.62,.62):
        tube([(x,.30,2.02),(x,.30,2.75)],.004,blk);lathe([(.022,.13),(.04,.11),(.135,0),(.131,0),(.036,.10)],(x,.30,1.90),mat('ls%f'%x,(.03,.10,.082),.35),48);lathe([(.034*math.sin(a),-.034*math.cos(a)) for a in np.linspace(.001,3.14,16)],(x,.30,1.925),mat('bb%f'%x,(.3,.28,.25),.3,emit=(1,.70,.40),es=22 if not day else 4),20);area((x,.30,1.89),(0,0,0),.20,(1,.74,.48),11 if not day else 4)
    # light
    if not day:
        world((.055,.075,.13),.5);area(((WX0+WX1)/2,BY+.08,1.58),(math.radians(90),0,math.pi),.7,(.34,.52,1),14,.85);area((1.5,1.6,1.9),(math.radians(-55),0,math.radians(48)),.9,(.45,.60,1),12 if cam!='phone' else 6)
    else:
        world((.36,.30,.26),.45);area(((WX0+WX1)/2,BY+.08,1.58),(math.radians(90),0,math.pi),.7,(1,.66,.40),42,.85);area((1.5,1.7,1.9),(math.radians(-55),0,math.radians(48)),1.1,(1,.84,.68),34 if cam!='phone' else 16)
    if cam=='phone':      # the phone leans on a tray
        tl=math.radians(17);R=Matrix.Rotation(-tl,3,'X');c=Vector((.02,.335,DZ+.0785));box((.0762,.0085,.158),c,blk,.0038,(-tl,0,0),5);p=quad(.0708,.1528,c+R@Vector((0,-.0047,0)),mat('pscr',(.004,.004,.005),.10),(math.pi/2-tl,0,0));p.name='phone_screen';p.pass_index=7;ev,ef=eggpts()
        for x,y,a,b in((.105,.285,.5,1.5),):me=D.meshes.new('e');me.from_pydata(ev,[],ef);me.update();me.polygons.foreach_set('use_smooth',[True]*len(ef));add(me,'e',D.materials['egg'],(x,y,DZ+ER),(0,math.pi/2,a))
    if cam in('wide','face') or state=='hand':
        kw=dict(female=True,curly=.050,beard=False,phones_=False,hooded=False,hair=(.011,.008,.007),skin=(.205,.098,.056),lips=(.20,.060,.052),hood=(.60,.53,.42),targets=SHAPE+MOOD[state if state in MOOD else 'smile'])
        lk={'wide':(-.10,.75,1.00),'face':(.16,.62,1.10),'roll':(EX,.27,DZ)}[cam]
        if state.startswith('smile'):lk=(.20,.66,1.165)
        pre=set(D.objects);person(look=lk,lean=7 if cam!='face' else 5,hands=((-.168,.085,.838),(.168,.085,.838)),cache='bake',**kw);apron(mat('apr',(.27,.060,.022),.85,bump=.2,bs=700));[(setattr(m,'iterations',26),setattr(m,'factor',.6)) for o_ in D.objects if o_.name.startswith('apron') for m in o_.modifiers if m.type=='SMOOTH'];[setattr(m,'thickness',.007) for o_ in D.objects if o_.name.startswith('apron') for m in o_.modifiers if m.type=='SOLIDIFY']
    if cam=='roll' and state=='hand':      # the hand comes down onto the wood
        bpy.context.view_layer.update()
        import bmesh
        for o in set(D.objects)-pre:      # everything below the counter goes, the camera sits where her knees are
            if o.type=='MESH' and o.name[:4] in('body','jean','apro','hood'):bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if (o.matrix_world@v.co).z<.735 or (o.name[:4]=='jean')],context='VERTS');bm.to_mesh(o.data);bm.free()
            o.matrix_world=Matrix.Translation((0,0,-.011))@o.matrix_world
    if cam=='face':
        if not day:area((-.72,.50,1.35),(math.radians(-78),0,math.radians(-125)),.35,(1,.50,.20),7.5);area((.62,.80,1.45),(math.radians(-66),0,math.radians(142)-math.pi),.5,(.55,.68,1),5);area((.25,.66,1.24),(math.radians(-90),0,math.radians(160)-math.pi),.08,(1,.92,.82),.55)
        else:area((.25,.66,1.24),(math.radians(-90),0,math.radians(160)-math.pi),.08,(1,.92,.82),.5);area((-.72,.50,1.35),(math.radians(-78),0,math.radians(-125)),.35,(1,.60,.30),7);area((.75,.95,1.55),(math.radians(-62),0,math.radians(142)-math.pi),.6,(1,.86,.70),11)
    if cam=='roll':area((.95,-.1,1.55),(0,math.radians(52),math.radians(-15)),.5,(1,.80,.58) if not day else (1,.86,.70),7 if not day else 8)
    if cam=='wide':area((.2,1.5,1.7),(math.radians(-68),0,0),.7,(1,.82,.62),9 if not day else 8)
def egg():
    ev,ef=eggpts(40,56);me=D.meshes.new('egg1');me.from_pydata(ev,[],ef);me.update();me.polygons.foreach_set('use_smooth',[True]*len(ef));o=add(me,'egg1',D.materials['egg']);o.rotation_mode='QUATERNION';return o
def floor():
    base();rr=random.Random(3);fl=tile('fl',(.030,.050,.048),(.012,.012,.012),.30,.30,.16);o=box((4,.06,4),(0,0,0),fl,0);o.rotation_euler=(math.pi/2,0,0);o.location=(.06,.07,-.03)
    st_=[(-.34,.44,9,.1),(.02,.50,8,-.06),(.36,.47,9,.05)]
    for i,(x,y,n,a) in enumerate(st_):stack(x,y,0,n,a,None,i+60)
    # white of the egg: a flat pool with a rounded rim;  yolk: a low dome
    nr,na=44,240;th=np.linspace(0,2*math.pi,na,endpoint=False);Rm=.060+.008*np.sin(th*2+.6)+.006*np.sin(th*3+2)+.003*np.sin(th*7)+.022*np.exp(-((np.angle(np.exp(1j*(th-3.9))))/.25)**2);v=[];f=[]
    for i in range(nr+1):
        q=i/nr;rr_=Rm*q;ed=Rm-rr_;hh=.0038*np.clip(ed/.010,0,1)**.5*(1+.5*np.exp(-(rr_/.034)**2))+.0003;v+=[(rr_[j]*math.cos(th[j]),rr_[j]*math.sin(th[j])*.88,hh[j]) for j in range(na)]
    f=[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(nr) for j in range(na)]
    w=D.materials.new('white');w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();t=nt.nodes.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.95,.93,.80,1);g=nt.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.03;di=nt.nodes.new('ShaderNodeBsdfDiffuse');di.inputs[0].default_value=(.75,.68,.45,1);x0=nt.nodes.new('ShaderNodeMixShader');x0.inputs[0].default_value=.10;x1=nt.nodes.new('ShaderNodeMixShader');fr=nt.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.45;out=nt.nodes.new('ShaderNodeOutputMaterial');L=nt.links.new;L(t.outputs[0],x0.inputs[1]);L(di.outputs[0],x0.inputs[2]);L(fr.outputs[0],x1.inputs[0]);L(x0.outputs[0],x1.inputs[1]);L(g.outputs[0],x1.inputs[2]);L(x1.outputs[0],out.inputs[0])
    me=D.meshes.new('wh');me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f));add(me,'wh',w)
    y=mat('yolk',(.88,.30,.020),.10);p=y.node_tree.nodes['Principled BSDF'];p.inputs['Subsurface Weight'].default_value=.4;p.inputs['Subsurface Radius'].default_value=(1,.35,.05);p.inputs['Subsurface Scale'].default_value=.010;p.inputs['Coat Weight'].default_value=1;p.inputs['Coat Roughness'].default_value=.02
    o=lathe([(.0215*math.cos(a)**.8 if a<1.56 else 0,.0125*math.sin(a)+.002) for a in np.linspace(0,math.pi/2,18)],(-.008,.004,.0),y,56);o.scale=(1.06,.97,1)
    # two halves of the shell
    sh=D.materials['egg'];inn=mat('inn',(.78,.70,.60),.5)
    for k,(loc,rot,up) in enumerate((((.064,-.030,.018),(2.0,.25,.6),1),((-.070,.036,.017),(1.2,-.4,2.3),-1))):
        v=[];f=[];n,m=14,56;r_=random.Random(k+4);jg=[r_.uniform(-.10,.13) for _ in range(14)];J=lambda j:jg[int(j/m*14)%14]*(1-(j/m*14)%1)+jg[(int(j/m*14)+1)%14]*((j/m*14)%1)
        for i in range(n+1):
            for j in range(m):a=(math.pi/2+J(j))*i/n;v.append((ER*math.sin(a)*math.cos(2*math.pi*j/m),ER*math.sin(a)*math.sin(2*math.pi*j/m),-EL*math.cos(a)))
        f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)];me=D.meshes.new('sh');me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(sh);me.materials.append(inn);o=add(me,'sh',None,loc,rot);q=o.modifiers.new('q','SOLIDIFY');q.thickness=.0006;q.offset=-1;q.material_offset=1
    for i in range(9):a=rr.uniform(0,6.28);d=rr.uniform(.05,.11);s=rr.uniform(.002,.005);box((s,s*1.3,.0006),(d*math.cos(a),d*math.sin(a),.0008 if d>.075 else .0045),sh,0,(rr.uniform(-.3,.3),rr.uniform(-.3,.3),a))
    world((.05,.07,.12),.5);area((-.75,.05,.55),(0,math.radians(-58),0),.5,(1,.45,.16),16);area((.5,.25,1.3),(0,math.radians(20),0),.35,(1,.80,.58),11);area((.1,1.1,1.0),(math.radians(-50)+math.pi/2*0,0,0),.8,(.40,.56,1),10)
def street(state):      # the shop: bread in the window, a glass door, first light; one customer outside
    base();rr=random.Random(11);wall=mat('wall',(.05,.105,.09),.7,bump=.08,bs=14);wd=mat('wd',(.17,.085,.04),.45,bump=.1,bs=9);blk=mat('blk',(.014,.014,.016),.35);br=mat('br',(.62,.40,.15),.28,1);fr=mat('fr',(.030,.055,.048),.35);fl=tile('fl',(.34,.33,.30),(.08,.08,.08),.30,.30,.22)
    o=box((5,.06,4.4),(0,0,0),fl,0);o.rotation_euler=(math.pi/2,0,0);o.location=(0,.9,-.03);box((5,4.4,.05),(0,.9,2.7),mat('ce',(.25,.24,.22),.9),0);Y=3.0
    dx0,dx1=-.52,.52;zt=2.16
    for a,b in((-2.5,-1.75),(1.75,2.5)):box((b-a,.1,2.7),((a+b)/2,Y+.05,1.35),wall,0)
    box((5,.1,.5),(0,Y+.05,2.45),wall,0)
    for a,b in((-1.75,dx0),(dx1,1.75)):box((b-a,.1,.62),((a+b)/2,Y+.05,.31),wall,0)
    for s in(-1,1):box((.05,4.4,2.7),(s*2.0,.9,1.35),wall,0)
    for x in(-1.72,dx0-.03,dx1+.03,1.72):box((.06,.09,zt),(x,Y,zt/2),fr,.004)
    box((3.5,.09,.06),(0,Y,zt),fr,.004)
    for x in(dx0+.05,dx1-.05):box((.09,.05,zt-.05),(x,Y,zt/2),fr,.006)
    box((.95,.05,.22),(0,Y,.14),fr,.006);box((.95,.05,.10),(0,Y,zt-.09),fr,.006);tube([(dx0+.12,Y-.07,.85),(dx0+.12,Y-.07,1.25)],.011,br);quad(dx1-dx0-.18,1.8,(0,Y,1.15),glassmat('gl',.008,(.97,.98,.98)))
    # the sign on a string:  OPEN, read from outside, so its back is towards us
    # bread: a long table in front and a rack at the side, all full
    cr=[crust('ca',(.36,.15,.05)),crust('cb',(.27,.10,.032),.55,.8),crust('cc',(.44,.21,.075),.6,.85)]
    box((2.6,.62,.05),(0,.92,.80),wd,.006);box((2.5,.52,.78),(0,.92,.39),wall,.004)
    for r in range(3):
        for i in range(6):x=-1.0+i*.37+(.15 if r%2 else 0);loaf((x+rr.uniform(-.01,.01),.73+r*.19,.825+.02*r),.36,.066,.088,cr[(i+r)%3],.42+rr.uniform(-.08,.08),4)
    for z in(.5,.95,1.4,1.85):
        for s in(-1,1):
            box((.34,1.5,.03),(s*1.78,2.05,z),wd,.004);[loaf((s*1.75,1.45+i*.24,z+.015),.26,.07,.09,cr[(i+int(z*10))%3],rr.uniform(-.15,.15)) for i in range(6)]
    for x in(-.62,.62):tube([(x,.92,2.02),(x,.92,2.7)],.004,blk);lathe([(.022,.13),(.04,.11),(.135,0),(.131,0),(.036,.10)],(x,.92,1.90),mat('ls%f'%x,(.03,.10,.082),.35),48);lathe([(.034*math.sin(a),-.034*math.cos(a)) for a in np.linspace(.001,3.14,16)],(x,.92,1.925),mat('bb%f'%x,(.3,.28,.25),.3,emit=(1,.70,.40),es=20),20);area((x,.92,1.89),(0,0,0),.20,(1,.74,.48),12)
    # street before sunrise
    sk=quad(40,18,(0,24,7),mat('sky',(0,0,0),1,emit=(.34,.42,.72),es=1.15),(math.pi/2,0,0));sk.visible_shadow=False;box((40,22,.05),(0,Y+11.2,-.10),mat('road',(.045,.05,.06),.22,bump=.25,bs=5),0);box((40,1.7,.06),(0,Y+.95,-.05),mat('pav',(.20,.20,.21),.6,bump=.2,bs=8),0);bd=[mat(f'bd{i}',c,.9) for i,c in enumerate([(.13,.11,.11),(.09,.10,.13),(.15,.12,.09)])]
    for i in range(9):
        x=-9+i*2.3;h=rr.uniform(4.2,6.6);box((2.25,3,h),(x,Y+9.5,h/2-.1),bd[i%3],0)
        for a in range(3):
            for b in range(3):quad(.42,.72,(x-.68+a*.68,Y+7.98,1.3+b*1.35),mat(f'wn{i}{a}{b}',(.02,.025,.04),.2,emit=(1,.66,.34),es=rr.choice((0,0,0,0,.8))),(math.pi/2,0,0))
    for x in(-2.2,3.0):tube([(x,Y+5.5,0),(x,Y+5.5,3.3)],.045,blk);lathe([(.14*math.sin(a),-.16*math.cos(a)) for a in np.linspace(.01,3.13,16)],(x,Y+5.5,3.4),mat(f'sl{x}',(0,0,0),1,emit=(1,.60,.26),es=16),20)
    world((.22,.28,.44),.55);area((0,Y+2.8,3.6),(math.radians(38),0,0),3.,(.50,.62,1),130);area((0,-.6,2.2),(math.radians(55),0,0),1.2,(1,.78,.55),10)
    if state=='man':
        a=set(D.objects);person(look=tuple(C+Vector((0,0,.06))),lean=2,grip=(C,UP,N),beard=True,beardlen=.030,phones_=False,cache='inn_s',hair=(.16,.15,.14),skin=(.50,.30,.21),hood=(.33,.20,.045),beanie=(.045,.07,.12),targets=[('macrodetails/caucasian-male-old',.62),('macrodetails/caucasian-male-young',-.62),('head/head-round',.25),('nose/nose-scale-horiz-incr',.25),(U+'eyebrows-left-inner-up',.6),(U+'eyebrows-right-inner-up',.6)],stand=2)
        e=Matrix((XR,UP,N)).transposed().to_euler();box((.0762,.158,.0085),C,blk,.0038,e,5);quad(.0708,.1528,C+N*.0047,mat('pscr',(0,0,0),.2,emit=(.80,.88,1),es=3.0),e)
        for sx in(-1,1):box((.098,.27,.085),(sx*.105,-.33,-.315),mat(f'sh_{sx}',(.03,.022,.018),.5),.035,(0,0,-sx*.1),5)
        bpy.context.view_layer.update();M=Matrix.Translation((.05,Y+.62,.36))@Matrix.Rotation(math.radians(168),4,'Z')
        for o in set(D.objects)-a:o.matrix_world=M@o.matrix_world
        area((.02,Y+.30,1.25),(math.radians(108),0,0),.14,(.75,.85,1),.45);area((.75,Y+.25,2.5),(math.radians(0),math.radians(35),0),.4,(1,.76,.5),12)
CAM={'roll':((.64,-.33,.945),(.140,.120,.712),40,3.2),'floor':((.03,-.40,.34),(.0,.035,.015),52,3.2),'wide':((.05,2.35,1.38),(.0,-.25,1.06),46,3.2),'face':((.34,.60,1.15),(.012,-.17,1.165),58,2.8),'phone':((-.035,-.22,.965),(.022,.335,.800),72,3.6),'shop':((-.10,-.75,1.40),(.02,3.,1.16),40,3.2)}
def qroll(y,a0=0):      # the egg lies on its side across the way and rolls towards the edge
    from mathutils import Quaternion as Q
    return Q((1,0,0),y/ER+a0)@Q((0,1,0),math.pi/2)
if __name__=='__main__':
    import time;t=time.time();name,cam,state,w,h,spp=sys.argv[1:7];w,h=int(w),int(h);ex=sys.argv[7] if len(sys.argv)>7 else None
    reset(w,h,int(spp));s=bpy.context.scene
    if cam=='floor':floor()
    elif cam=='shop':street(state)
    else:kitchen(cam,state)
    l,a,le,f=CAM[cam];L=Vector(l);bpy.context.view_layer.update();o=D.objects.get('phone_screen')
    if cam in('wide','face'):e=max((s['eye_l'],s['eye_r']),key=lambda q:-(Vector(q)-L).length);fd=(Vector(e)-L).length*(.985 if cam=='face' else 1)
    elif cam=='roll':fd=(Vector((EX,.10,DZ))-L).length
    elif cam=='phone':fd=(o.matrix_world.translation-L).length
    elif cam=='shop':fd=3.9
    else:fd=(Vector((0,-.01,.01))-L).length
    look(l,a,le,f,fd);bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wc
    P=lambda ob:[[wc(s,s.camera,ob.matrix_world@v.co).x*1152,(1-wc(s,s.camera,ob.matrix_world@v.co).y)*2048] for v in ob.data.vertices]
    if o:json.dump(P(o),open(f'{name}.quad.json','w'))
    print('built',round(time.time()-t),flush=True);r=s.render;bd=None
    if ex and ex.startswith('seq='):      # seq=<file>: list of [y, z, roll, tilt] for each frame, from ep11_seq.py
        K=json.load(open(ex[4:]));o=egg();from mathutils import Quaternion as Q;r.use_persistent_data=True;r.use_border=True;r.use_crop_to_border=False;B={}
        for i,(x,y,z,ro,ti) in enumerate(K):
            o.location=(x,y,z);o.rotation_quaternion=Q((0,0,1),ti)@Q((1,0,0),ro)@Q((0,1,0),math.pi/2);o.keyframe_insert('location',frame=i+1);o.keyframe_insert('rotation_quaternion',frame=i+1)
        try:
            for fc in (o.animation_data.action.fcurves if hasattr(o.animation_data.action,'fcurves') else [c for ly in o.animation_data.action.layers for st_ in ly.strips for cb in st_.channelbags for c in cb.fcurves]):
                for kp in fc.keyframe_points:kp.interpolation='LINEAR'
        except Exception as e_:print(e_)
        r.use_motion_blur=True;r.motion_blur_shutter=.45;sel=range(len(K)) if len(sys.argv)<9 else [int(q) for q in sys.argv[8].split(',')]
        for i in sel:
            s.frame_set(i+1);bpy.context.view_layer.update();c=[wc(s,s.camera,Vector(K[j][:3])+Vector(d)) for j in(max(0,i-1),i,min(len(K)-1,i+1)) for d in((.075,0,0),(-.075,0,0),(0,.065,0),(0,-.065,0),(0,0,.035),(0,0,-.03),(-.06,-.06,-.022),(.06,-.06,-.022))]
            b=[max(0,min(q.x for q in c)),max(0,min(q.y for q in c)),min(1,max(q.x for q in c)),min(1,max(q.y for q in c))]
            if b[2]-b[0]<.01 or b[3]-b[1]<.01:continue
            r.border_min_x,r.border_min_y,r.border_max_x,r.border_max_y=b;B[i]=[b[0],1-b[3],b[2],1-b[1]];render(f'/home/claude/movie/{name}_{i:03d}.png');print(i,round(time.time()-t),flush=True)
        json.dump(B,open(f'{name}.box.json','w'));sys.exit()
    if 'blink' in state:e=[wc(s,s.camera,Vector(s[k])) for k in('eye_l','eye_r')];bd=(min(q.x for q in e)-.09,min(q.y for q in e)-.035,max(q.x for q in e)+.09,max(q.y for q in e)+.045)
    if ex:bd=[float(x) for x in ex.split(',')]
    if bd:r.use_border=True;r.use_crop_to_border=False;r.border_min_x=max(0,bd[0]);r.border_min_y=max(0,bd[1]);r.border_max_x=min(1,bd[2]);r.border_max_y=min(1,bd[3]);json.dump([r.border_min_x,1-r.border_max_y,r.border_max_x,1-r.border_min_y],open(f'{name}.box.json','w'))
    render(f'/home/claude/movie/{name}.png');print(name,'done',round(time.time()-t),'s')
    if w>1000 and not bd:
        s.cycles.use_denoising=False;s.cycles.samples=1;s.cycles.max_bounces=0;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;s.camera.data.dof.use_dof=False;im=s.render.image_settings
        for q in D.objects:
            if q.data and getattr(q.data,'materials',None) and any(m and m.name=='gl' for m in q.data.materials):q.hide_render=True
        try:im.media_type='MULTI_LAYER_IMAGE'
        except Exception as e:print(e)
        im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True);import OpenEXR;ch={}
        for p in OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True).parts:ch.update(p.channels)
        g=lambda f:np.array(ch[[c for c in ch if f(c)][0]].pixels,np.float32);z=g(lambda c:'epth' in c or c.endswith('.Z') or c.endswith('.V'));np.save(f'zz_{name}.npy',z)
        if cam=='phone':i=[c for c in ch if 'ndex' in c];np.save(f'mm_{name}.npy',(np.array(ch[i[0]].pixels,np.float32)==7).astype(np.uint8))
