# Film 07 set: an office after the lights go off, and a street crossing at night with a pedestrian signal.
# python3 ep07_set.py <plate> <cam: office|wide|face|phone|sign> <state> <w> <h> <samples>
#   office: lit | dark | door (light from the corridor; ep07_seq.py adds his moving shadow)      sign: red | green
#   wide, face, phone: cold | smile [_blink | _blinkhalf]; wide also: gone (nobody there, green)
# The street ground is at GZ, so the standing man keeps the arm numbers of the bus pose.
from setb import *
import setb,json,os,sys
from human import person,fabric
from ep04_set import C,N,UP,XR,glassmat
from PIL import Image,ImageDraw
U='expression/units/caucasian/';GZ=-.36
SHAPE=[(f'eyes/{s}-eye-{k}-incr',.38) for s in 'lr' for k in ('height1','height2','height3')]+[(f'eyes/{s}-eye-scale-incr',.12) for s in 'lr']+[('macrodetails/caucasian-male-old',.30),('macrodetails/caucasian-male-young',-.30)]
OP=lambda v:[(U+'eye-left-opened-up',v),(U+'eye-right-opened-up',v)]
MOOD={'cold':[(U+'eyebrows-left-inner-up',.45),(U+'eyebrows-right-inner-up',.45),(U+'mouth-open',.10)]+OP(.6),
 'smile':[(U+'mouth-corner-puller',.74),(U+'eyebrows-left-up',.03),(U+'eyebrows-right-up',.03)]+OP(.30)}
for k in list(MOOD):
    for q,w_ in(('_blink',1),('_blinkhalf',.52)):MOOD[k+q]=[(n,w) for n,w in MOOD[k] if 'opened-up' not in n]+[(U+'eye-left-closure',w_),(U+'eye-right-closure',w_)]
RED,GRN=(1,.045,.02),(.03,1,.38)
def manpic(walk):      # the little man in the lamp, made of light dots
    n=900;i=Image.new('L',(n,n),0);d=ImageDraw.Draw(i);d.ellipse((392,110,508,226),fill=255);L=lambda p,w:(d.line(p,fill=255,width=w,joint='curve'),[d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=255) for x,y in p])
    if walk:L([(450,300),(440,520)],120);L([(470,290),(570,390),(640,480)],52);L([(430,290),(330,380),(290,490)],52);L([(455,520),(540,650),(600,790)],64);L([(430,520),(390,660),(280,770)],64)
    else:L([(450,310),(450,520)],150);L([(362,290),(345,540)],50);L([(538,290),(555,540)],50);L([(410,520),(410,780)],66);L([(490,520),(490,780)],66)
    a=np.array(i).astype(float)/255;yy,xx=np.mgrid[0:n,0:n];q=25;dot=np.clip(1.25-np.hypot((xx+(yy//q%2)*q/2)%q-q/2,yy%q-q/2)/9.,0,1);o=np.clip(a*(.28+dot),0,1);return o
def lampimg(col,walk,name):
    a=manpic(walk)[...,None];hot=np.array([min(1,c*.5+.5*max(col)*(.55 if c<.5 else 1)) for c in col]);im=a*(np.array(col)**.45)*.9+np.array(col)**.6*.05;p=f'/tmp/{name}.png';Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).save(p);return p
def signal(loc,rz,state,k=1.,es=7.):      # housing with two round lamps; red above, green below
    M=Matrix.Translation(loc)@Matrix.Rotation(rz,4,'Z');hs=mat('hs'+str(loc[0]),(.012,.014,.014),.42,bump=.05,bs=90)
    def pt(o):o.matrix_world=M@Matrix.Translation(o.location)@o.rotation_euler.to_matrix().to_4x4();return o
    pt(box((.30*k,.16*k,.62*k),(0,0,0),hs,.022*k,(0,0,0),5));pt(box((.36*k,.012*k,.68*k),(0,.055*k,0),hs,.02*k,(0,0,0),4))
    for z,c,w,nm,on in((.145,RED,False,'red',state=='red'),(-.145,GRN,True,'green',state=='green')):
        z*=k;pt(lathe([(.118*k,0),(.128*k,0),(.128*k,.02*k),(.118*k,.02*k),(.118*k,0)],(0,-.080*k,z),hs,64,(math.pi/2,0,0)))
        m=mat('ln'+nm+str(loc[0]),(.010,.011,.011),.16);
        if on:t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=D.images.load(lampimg(c,w,'lamp_'+nm),check_existing=True);p=m.node_tree.nodes['Principled BSDF'];m.node_tree.links.new(t.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=es
        n=64;me=D.meshes.new('ln');me.from_pydata([(.119*k*math.cos(2*math.pi*i/n),.119*k*math.sin(2*math.pi*i/n),0) for i in range(n)],[],[tuple(range(n))]);u=me.uv_layers.new()
        for i in range(n):u.data[i].uv=(.5+.5*math.cos(2*math.pi*i/n),.5+.5*math.sin(2*math.pi*i/n))
        me.update();pt(add(me,'lens',m,(0,-.0835*k,z),(math.pi/2,0,0)))
        # visor: the upper two thirds of a tube
        v=[];f=[];nn=40
        for j,(y,r) in enumerate(((-.095,.130),(-.235,.137),(-.235,.131),(-.095,.124))):
            for i in range(nn):a=math.radians(-28+236*i/(nn-1));v.append((r*k*math.cos(a),y*k*(1 if y>-.2 else 1-.25*max(0,-math.sin(a)+.1)),z+r*k*math.sin(a)))
        for j in range(3):
            for i in range(nn-1):f.append((j*nn+i,j*nn+i+1,(j+1)*nn+i+1,(j+1)*nn+i))
        me=D.meshes.new('vis');me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f));o=add(me,'vis',hs);o.matrix_world=M
        if on:l=area((0,0,0),(0,0,0),.16*k,c,2.0*k*k);l.data.shape='DISK';l.visible_glossy=False;l.matrix_world=M@Matrix.Translation((0,-.13*k,z))@Matrix.Rotation(math.pi/2,4,'X')
def bokeh(n,xr,y,zr,seed,s=(.04,.075),es=(7,15)):
    rr=random.Random(seed);v=[(1,.42,.10),(1,.52,.20),(1,.62,.30),(1,.75,.5),(.35,.55,1),(.2,.85,.7),(1,.10,.05)]
    for i in range(n):q=rr.uniform(*s);lathe([(q*math.sin(a),-q*math.cos(a)) for a in np.linspace(.01,3.13,10)],(rr.uniform(*xr),y+rr.uniform(-1,1),rr.uniform(*zr)),mat(f'bk{seed}{i}',(0,0,0),1,emit=rr.choice(v),es=rr.uniform(*es)),14)
def shoppic(i,c,w):      # what one sees through a lit shop window at night, already soft
    from PIL import ImageFilter
    rr=random.Random(40+i);W_,H_=int(640*w/1.75),640;im=Image.new('RGB',(W_,H_));d=ImageDraw.Draw(im);c=np.array(c)
    for y in range(H_):k=.95-.55*y/H_;d.line((0,y,W_,y),fill=tuple(int(255*min(1,v*k)) for v in c))
    for r in range(3):
        y=190+r*140;d.rectangle((30,y,W_-30,y+9),fill=tuple(int(255*v*.22) for v in c));x=44
        while x<W_-80:
            q=rr.randint(22,64);h=rr.randint(34,104);k=rr.uniform(.12,.62);b=rr.choice([(1,.35,.2),(.35,.6,.65),(1,.8,.5),(.5,.55,.35),(.9,.85,.8)]);d.rectangle((x,y-h,x+q,y-1),fill=tuple(int(255*k*v*(.4+.6*u)) for v,u in zip(b,c)));x+=q+rr.randint(3,26)
    for x in range(90,W_,170):d.ellipse((x-24,38,x+24,86),fill=(255,250,236));d.line((x,0,x,40),fill=(30,20,14),width=4)
    p=f'/tmp/shop{i}.png';im.filter(ImageFilter.GaussianBlur(3)).save(p);return p
def street(cam,state):
    grn=state.startswith('smile') or state in('gone','green','stay');sg='green' if grn else 'red';blk=mat('blk',(.012,.012,.014),.3);st=mat('st',(.05,.055,.06),.35,.8);rr=random.Random(12)
    pav=mat('pav',(.055,.056,.062),.16,bump=.35,bs=5);road=mat('road',(.018,.019,.023),.10,bump=.25,bs=5)
    box((30,3.4,.12),(0,-1.45,GZ-.06),pav,.01)
    for i in range(24):box((.006,3.4,.004),(-6+i*.5,-1.45,GZ+.0005),blk,0)
    box((30,.14,.15),(0,.30,GZ-.07),mat('kerb',(.16,.16,.16),.35,bump=.2,bs=20),.015);box((40,14,.05),(0,7.3,GZ-.16),road,0)
    for i in range(9):box((.48,4.2,.004),(-3.9+i*.98,3.1,GZ-.132),mat('zb%d'%i,(.42,.42,.40),.32,bump=.3,bs=9),0)
    # shop fronts behind him
    wl=mat('wl',(.045,.035,.034),.85,bump=.3,bs=8);Y=-3.6;box((16,.3,6),(0,Y-.35,2.6),wl,0);fr=mat('fr',(.02,.03,.03),.4)
    for i,(x,w,c,e) in enumerate(((-3.6,1.9,(1,.62,.30),1.5),(-1.35,1.9,(1,.70,.42),2.1),(.95,1.7,(.50,.74,1),.9),(3.2,2.,(1,.58,.26),1.6))):
        quad(w,1.75,(x,Y-.17,1.05+GZ+.35),mat(f'sh{i}',(0,0,0),1,img=shoppic(i,c,w),es=e*.42),(math.pi/2,0,math.pi));box((w+.14,.10,.09),(x,Y-.12,2.33+GZ),fr,.01);box((w+.14,.10,.42),(x,Y-.12,.22+GZ),fr,.01)
        for a in(-.5,0,.5):box((.055,.08,1.8),(x+a*w,Y-.11,1.4+GZ),fr,.004)
        for a in range(7):box((rr.uniform(.08,.2),.06,rr.uniform(.12,.42)),(x-w/2+.2+a*w/7,Y-.13,.62+GZ+rr.choice((0,.55))),mat(f'gd{i}{a}',rr.choice([(.02,.02,.02),(.10,.03,.02),(.03,.06,.05)]),.7),.01)
        box((w+.2,.5,.03),(x,Y+.12,2.62+GZ),mat(f'aw{i}',rr.choice([(.16,.03,.025),(.03,.08,.075)]),.7),.004,(math.radians(22),0,0))
    for x in(-2.6,1.9):quad(.75,1.1,(x,Y-.18,3.6+GZ),mat(f'uw{x}',(0,0,0),1,emit=(1,.62,.32),es=.32),(math.pi/2,0,math.pi))
    # his side of the crossing: a pole with the same signal, seen from across the street
    if cam=='wide':
        px=-.44;tube([(px,-.30,GZ),(px,-.30,2.25)],.038,st);signal((px+.0,-.16,1.90),math.pi,sg,.62,5.5);box((.11,.09,.17),(px,-.235,.78),mat('btn',(.62,.36,.02),.4),.012);lathe([(0,0),(.022,0),(.020,.010),(0,.012)],(px,-.19,.78),mat('bt2',(.5,.5,.5),.3,.8),24,(-math.pi/2,0,0))
    bokeh(26,(-5,5),Y+.2,(1.9,3.2),7,(.03,.05),(5,10))
    # the phone
    e=Matrix((XR,UP,N)).transposed().to_euler()
    if state!='gone':
        box((.0762,.158,.0085),C,blk,.0038,e,5);p=quad(.0708,.1528,C+N*.0047,mat('pscr',(.004,.004,.005),.10),e);p.name='phone_screen';p.pass_index=7
        look_=tuple(C+Vector((-.02,0,.17 if cam=='face' else .10 if cam=='wide' else 0)))
        if state.startswith('smile'):look_=(-.25,1.6,1.30)
        person(look=look_,lean=3,grip=(C,UP,N),beard=True,phones_=False,cache='street',beanie=(.30,.150,.022),hair=(.045,.022,.011),skin=(.52,.285,.195),hood=(.115,.135,.060),targets=SHAPE+MOOD.get(state,MOOD['cold']),stand=True)
    # light: cold sky, warm shops behind, the colour of the signal from the front
    world((.030,.042,.075),.55);col=(1,.10,.05) if not grn else (.34,1,.50) if cam=='face' else (.10,1,.42)
    bk={'face':.36,'phone':.22}.get(cam,.6);area((-1.9,-2.9,1.9),(math.radians(72),0,math.radians(-35)),1.4,(1,.66,.36),42*bk);area((2.0,-2.4,2.1),(math.radians(68),0,math.radians(42)),1.2,(1,.60,.30),34*bk)
    k={'wide':(60,1.5),'face':(17,.5),'phone':(10,.4)}[cam]
    area((-1.15,3.0,1.75),(math.radians(-82),0,math.radians(-20)+math.pi*0),k[1],col,k[0] if not grn else k[0]*.40)
    area((1.6,2.4,2.3),(math.radians(-62),0,math.radians(33)),1.,(.58,.72,1),{'wide':26,'face':11,'phone':16}[cam])
    if state!='gone':area(C+N*.012,e,.065,(.72,.84,1),{'wide':1.1,'face':1.0,'phone':.1}[cam],.14)
    if cam=='face' and grn:area((-.95,1.3,1.45),(math.radians(-80),0,math.radians(-38)),.4,(1,.80,.62),5.5)
    if cam=='face':area((-.02,.60,1.30),(math.radians(-90),0,0),.10,(.95,.95,1),.55)
def sign(state):
    signal((0,0,0),0,state,1.,6.5);st=mat('st',(.05,.055,.06),.35,.8);tube([(0,.17,-3),(0,.17,1)],.05,st);bokeh(60,(-3.6,3.6),7,(-3.6,3.8),3,(.05,.10),(3,8));world((.012,.018,.035),1.)
    bd=mat('bd',(.012,.016,.026),.9);rr=random.Random(3)
    for i in range(9):h=rr.uniform(2,7);box((1.5,1,h),(-6+i*1.5,9,h/2-4),bd,0)
    area((-1.1,-1.0,.9),(math.radians(62),0,math.radians(-48)),.6,(.55,.70,1),13);area((1.0,.7,.3),(math.radians(100),0,math.radians(120)),.5,(1,.55,.22),16)
def ghost(P):
    for o in P:o.visible_camera=False;o.visible_glossy=False;o.visible_diffuse=False
MON=Vector((0,-.02,1.245));MWI,MHI=.665,.4156
def office(state):
    wall=mat('wall',(.20,.235,.26),.92,bump=.15,bs=24);wood=mat('wood',(.22,.115,.058),.36,bump=.12,bs=9);blk=mat('blk',(.013,.013,.015),.4);wh=mat('wh',(.5,.49,.46),.6)
    WY=-.52;box((6,.1,3.2),(0,WY-.05,1.5),wall,0);box((6,7,.05),(0,2.8,-.03),mat('fl',(.06,.045,.036),.4,bump=.1,bs=6),0);box((6,7,.05),(0,2.8,2.95),wall,0);box((.1,7,3.2),(2.2,2.8,1.5),wall,0);box((.1,7,3.2),(-2.2,2.8,1.5),wall,0)
    box((1.9,.74,.036),(0,.03,.735),wood,.006);[box((.05,.05,.72),(sx*.88,.03+sy*.3,.36),blk,.004) for sx in(-1,1) for sy in(-1,1)]
    # monitor, keyboard, mouse
    box((MWI+.022,.028,MHI+.024),MON+Vector((0,-.016,0)),blk,.008,(0,0,0),4);q=quad(MWI,MHI,MON+Vector((0,.0004,0)),mat('pscr',(.004,.004,.005),.25),(math.pi/2,0,math.pi));q.name='phone_screen';q.pass_index=7
    box((.05,.03,.26),(0,-.06,.90),blk,.006);box((.26,.20,.012),(0,-.05,.759),blk,.005);al=mat('al',(.30,.31,.33),.34,.9);kc=mat('key',(.035,.036,.04),.5);box((.36,.125,.014),(-.02,.24,.761),al,.005,(0,0,0),4)
    for r in range(5):
        for c in range(14):box((.0205,.0195,.005),(-.02-.1595+c*.0245,.24-.048+r*.024,.7695),kc,.0015)
    lathe([(0,0),(.030,0),(.031,.010),(.022,.026),(0,.030)],(.27,.25,.753),kc,32).scale=(1,1.6,1)
    # mug, notebook, plant, notes on the wall, a picture
    mug=mat('mug',(.55,.20,.05),.35);mx,my=-.42,.20;lathe([(0,0),(.034,0),(.040,.006),(.041,.085),(.038,.087),(.036,.082),(.035,.012),(0,.01)],(mx,my,.753),mug);tube([(mx-.041-.027*math.sin(a),my,.796+.027*math.cos(a)) for a in np.linspace(.25,math.pi-.25,16)],.0052,mug)
    lf=mat('leaf',(.045,.13,.05),.5);px,py=.50,-.16;lathe([(0,0),(.055,0),(.070,.12),(.062,.12),(.05,.02),(0,.02)],(px,py,.753),wh);rr=random.Random(6)
    for i in range(26):
        a=i*2.4;L=.10+.15*rr.random();x1,y1=px+L*math.cos(a),py+.6*L*math.sin(a);z1=.88+L*(1.5-1.2*(i%3==0));tube([(px,py,.86),(px+.5*L*math.cos(a),py+.3*L*math.sin(a),.87+L),(x1,y1,z1)],.0022,lf);lathe([(0,-.045),(.024,-.008),(.021,.014),(0,.05)],(x1,y1,z1),lf,10,(rr.random()*2,rr.random()*2,0))
    for x,z,c,a in((.44,1.52,(.70,.48,.06),.06),(.53,1.50,(.60,.20,.16),-.05),(.45,1.42,(.16,.42,.48),-.03)):box((.076,.003,.076),(x,WY+.003,z),mat('no%f'%x,c,.8),0,(0,a,0))
    x=-.40;box((.30,.02,.40),(x,WY+.012,1.80),blk,.003);box((.27,.004,.37),(x,WY+.024,1.80),wh,0);lathe([(0,0),(.075,0)],(x,WY+.0275,1.83),mat('dot',(.62,.20,.05),.7),48,(-math.pi/2,0,0));box((.15,.003,.012),(x,WY+.0275,1.70),blk,0)
    # hook with an empty hanger: the jacket is gone
    box((.05,.02,.05),(.30,WY+.015,1.93),blk,.006);tube([(.30,WY+.02,1.93),(.30,WY+.06,1.925),(.30,WY+.065,1.95)],.005,blk);tube([(.30,WY+.055,1.915),(.30,WY+.055,1.885),(.165,WY+.055,1.80),(.435,WY+.055,1.80),(.30,WY+.055,1.885)],.0045,wood)
    if state=='lit':
        world((.55,.60,.70),.16);area((0,.9,2.85),(0,0,0),1.1,(1,.90,.76),42,.35);area((-1.0,2.6,2.85),(0,0,0),1.1,(1,.90,.76),40,.35)
    else:
        world((.10,.15,.28),.34);area((-2.0,1.2,1.7),(0,math.radians(-90),0),1.1,(.36,.52,1),15,1.5);area((1.9,1.4,1.8),(0,math.radians(90),0),.6,(1,.52,.22),3.0,1.2)
    area(MON+Vector((0,.02,0)),(-math.pi/2,0,0),MWI*.95,(.62,.78,1),2.2 if state!='lit' else 1.2,MHI*.95)
    if state=='door':
        inv=mat('inv',(0,0,0),1);Y=3.2;DX=-.35      # the doorway behind the camera, seen only as light
        P=[box((4,.02,4),(DX-.42-2,Y,1.2),inv,0),box((4,.02,4),(DX+.42+2,Y,1.2),inv,0),box((6,.02,3),(DX,Y,2.05+1.5),inv,0)]
        s_=D.collections.new('door');[s_.objects.link(o) for o in P];ghost(P)
        l=D.lights.new('co','SPOT');l.energy=5200;l.color=(1,.74,.42);l.spot_size=math.radians(28);l.shadow_soft_size=.16;o=D.objects.new('co',l);bpy.context.collection.objects.link(o);o.location=(DX-1.2,12.5,1.75);o.rotation_euler=(Vector((DX,Y,1.25))-o.location).to_track_quat('-Z','Y').to_euler()
CAM={'office':((-.10,2.02,1.40),(.005,0,1.135),40,4.),'wide':((-.02,3.02,.92),(-.128,-.3,1.345),64,2.6),'face':((-.30,.52,1.10),(.006,-.20,1.165),60,2.6),'phone':(tuple(C+N*.37+UP*.012),tuple(C-UP*.022),50,3.),'sign':((-.42,-1.65,-.30),(.0,0,-.075),62,2.8)}
if __name__=='__main__':
    import time;t=time.time();name,cam,state,w,h,spp=sys.argv[1:7];w,h=int(w),int(h)
    reset(w,h,int(spp));office(state) if cam=='office' else sign(state) if cam=='sign' else street(cam,state);l,a,le,f=CAM[cam];s=bpy.context.scene;bpy.context.view_layer.update();o=D.objects.get('phone_screen');L=Vector(l)
    if cam=='office':fd=(MON-L).length
    elif cam=='phone':fd=(C-L).length
    elif cam=='sign':fd=(Vector((0,-.09,0))-L).length
    elif state=='gone':fd=3.2
    else:e=max((s['eye_l'],s['eye_r']),key=lambda q:-(Vector(q)-L).length);fd=(Vector(e)-L).length*(.985 if cam=='face' else 1)
    look(l,a,le,f,fd);bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wc
    if o:json.dump([[wc(s,s.camera,o.matrix_world@v.co).x*1152,(1-wc(s,s.camera,o.matrix_world@v.co).y)*2048] for v in o.data.vertices],open(f'{name}.quad.json','w'))
    print('built',round(time.time()-t))
    if len(sys.argv)>7:r=s.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x,r.border_min_y,r.border_max_x,r.border_max_y=[float(x) for x in sys.argv[7].split(',')];render(f'/home/claude/movie/{name}.png');sys.exit()      # only a part, from the bottom left
    if 'blink' in state:
        e=[wc(s,s.camera,Vector(s[k])) for k in('eye_l','eye_r')];r=s.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x=max(0,min(q.x for q in e)-.09);r.border_max_x=min(1,max(q.x for q in e)+.09);r.border_min_y=min(q.y for q in e)-.035;r.border_max_y=max(q.y for q in e)+.045;json.dump([r.border_min_x,1-r.border_max_y,r.border_max_x,1-r.border_min_y],open(f'{name}.box.json','w'));render(f'/home/claude/movie/{name}.png');sys.exit()
    render(f'/home/claude/movie/{name}.png');print(name,'done',round(time.time()-t),'s')
    if w>1000:
        s.cycles.use_denoising=False;s.cycles.samples=1;s.cycles.max_bounces=0;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;s.camera.data.dof.use_dof=False;im=s.render.image_settings
        try:im.media_type='MULTI_LAYER_IMAGE'
        except Exception as e:print(e)
        im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True);import OpenEXR;ch={}
        for p in OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True).parts:ch.update(p.channels)
        g=lambda f:np.array(ch[[c for c in ch if f(c)][0]].pixels,np.float32);z=g(lambda c:'epth' in c or c.endswith('.Z') or c.endswith('.V'));np.save(f'zz_{name}.npy',z);i=[c for c in ch if 'ndex' in c];np.save(f'mm_{name}.npy',(np.array(ch[i[0]].pixels,np.float32)==7).astype(np.uint8)) if i else None
