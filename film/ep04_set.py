# Film 04 set: a night bus in the rain, a student in a yellow hoodie and a beanie, a bus shelter with a lit advert.
# python3 ep04_set.py <plate> <cam: phone|wide|bface|stop> <face cold|grin|up> <w> <h> <samples>
from setb import *
import setb,json,os,sys
from human import person,fabric
import human
U='expression/units/caucasian/'
SHAPE=[('macrodetails/african-male-young',.62),('macrodetails/caucasian-male-young',-.62)]+[(f'eyes/{s}-eye-scale-incr',.12) for s in 'lr']
MOOD={'cold':[(U+'eyebrows-left-inner-up',.45),(U+'eyebrows-right-inner-up',.45),(U+'eye-left-opened-up',.45),(U+'eye-right-opened-up',.45),(U+'mouth-open',.12)],
 'grin':[(U+'mouth-corner-puller',.72),(U+'eyebrows-left-up',.20),(U+'eyebrows-right-up',.20),(U+'eye-left-opened-up',.36),(U+'eye-right-opened-up',.36)]}
MOOD['up']=MOOD['cold']
for k in('cold','grin'):
    for q,w_ in(('_blink',1),('_blinkhalf',.52)):MOOD[k+q]=[(n,w) for n,w in MOOD[k] if 'opened-up' not in n]+[(U+'eye-left-closure',w_),(U+'eye-right-closure',w_)]
C=Vector((.060,.075,.975));EYE=Vector((0,-.235,1.165));N=(EYE-C).normalized();N=(N+Vector((.0,0,-.02))).normalized();XR=Vector((0,0,1)).cross(N).normalized();UP=N.cross(XR).normalized()
XW=.42          # window glass
def drops(x,y0,y1,z0,z1,n,seed,m,trails=60,big=1.):
    r=np.random.default_rng(seed);V=[];Fa=[];na,nb=9,4;k=0
    def one(y,z,ry,rz,h):
        nonlocal k
        for j in range(nb):
            e=j/(nb-1)*math.pi/2;c,s=math.cos(e),math.sin(e)
            for i in range(na):a=2*math.pi*i/na;V.append((x-h*s,y+ry*c*math.cos(a),z+rz*c*math.sin(a)*(1.25 if math.sin(a)<0 else 1)))
        for j in range(nb-1):
            for i in range(na):Fa.append((k+j*na+i,k+j*na+(i+1)%na,k+(j+1)*na+(i+1)%na,k+(j+1)*na+i))
        k+=na*nb
    for _ in range(n):q=.0008+.0030*r.random()**3.2;q*=big;one(r.uniform(y0,y1),r.uniform(z0,z1),q,q*r.uniform(1,1.35),q*.6)
    for _ in range(trails):
        y=r.uniform(y0,y1);z=r.uniform(z0+.1,z1);q=(.0022+.0016*r.random())*big;one(y,z,q,q*1.5,q*.7)
        for j in range(r.integers(5,16)):z+=.006+.012*r.random();y+=r.normal()*.0009;q2=q*r.uniform(.15,.42);one(y,z,q2,q2*2.2,q2*.6)
    me=D.meshes.new('dr');me.from_pydata(V,[],Fa);me.update();me.polygons.foreach_set('use_smooth',[True]*len(Fa));return add(me,'drops',m)
def glassmat(name,fac=.09,tintc=(.9,.96,.97)):
    m=D.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();t=nt.nodes.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(*tintc,1);g=nt.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.03;x=nt.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=fac;o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(t.outputs[0],x.inputs[1]);nt.links.new(g.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);return m
def pattern(name):      # bus moquette: small bright marks on teal
    m=mat(name,(.02,.07,.085),.95,sheen=.3);nt=m.node_tree;p=nt.nodes['Principled BSDF'];co=nt.nodes.new('ShaderNodeTexCoord');v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=34;v.distance='CHEBYCHEV';r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;r.color_ramp.interpolation='CONSTANT';e[0].position=0;e[0].color=(.30,.12,.03,1);e[1].position=.16;e[1].color=(.018,.060,.074,1);q=e.new(.50);q.color=(.010,.034,.045,1);nt.links.new(co.outputs['Object'],v.inputs['Vector']);nt.links.new(v.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],p.inputs['Base Color']);return m
def seat(x,y,mq,sh,rail,low=False):      # y: back of the cushion
    top=1.02 if not low else .94;h=top-.40
    box((.43,.43,.09),(x,y+.22,.43),mq,.03,(math.radians(4),0,0),4);box((.43,.075,h),(x,y-.035-.03,.40+h/2),mq,.030,(math.radians(7),0,0),4);box((.445,.03,h+.02),(x,y-.095-.03,.40+h/2),sh,.012,(math.radians(7),0,0),3)
    tube([(x-.15,y-.115,top-.02),(x-.15,y-.125,top+.045),(x+.15,y-.125,top+.045),(x+.15,y-.115,top-.02)],.011,rail)
def bus(cam,face):
    r=random.Random(3);wl=mat('wl',(.20,.215,.22),.55,bump=.05,bs=80);dk=mat('dk',(.035,.038,.042),.5);rub=mat('rub',(.012,.012,.013),.6);yl=mat('yl',(.72,.40,.02),.32);mq=pattern('mq');sh=mat('sh',(.10,.11,.12),.4);gl=glassmat('gl')
    L0,L1=-4.2,5.6;Y=(L0+L1)/2;LL=L1-L0;XO=-2.15
    fl=mat('fl',(.045,.048,.052),.30,bump=.12,bs=60);box((XW-XO+.2,LL,.05),((XW+XO)/2,Y,-.025),fl,0);box((XW-XO+.2,LL,.05),((XW+XO)/2,Y,2.22),mat('ce',(.30,.31,.32),.7),0)
    for x,s in((XW,1),(XO,-1)):
        X=x+s*.03;box((.06,LL,.86),(X,Y,.43),wl,.004);box((.06,LL,.38),(X,Y,2.03),wl,.004);box((.075,LL,.035),(X-s*.012,Y,.865),rub,.008);box((.075,LL,.035),(X-s*.012,Y,1.835),rub,.008)
        for y in np.arange(L0+.05,L1,1.62):box((.07,.085,1.0),(X-s*.005,y+(.62 if cam!='stop' else .17),1.35),dk,.01)
        if cam!='stop' or s<0:box((.004,LL,1.0),(x+s*.012,Y,1.35),gl,0)
        elif s>0:box((.004,LL,1.0),(x+s*.012,Y,1.35),glassmat('gl2',.035,(.97,.99,.99)),0)
    box((XW-XO+.2,.06,2.3),((XW+XO)/2,L0,1.1),dk,0);box((XW-XO+.2,.06,2.3),((XW+XO)/2,L1,1.1),dk,0)
    # ceiling lights
    led=mat('led',(0,0,0),1,emit=(.86,.95,1),es=3.2)
    for x in(-.42,-1.42):
        for y in np.arange(L0+.7,L1-.5,1.5):box((.10,1.05,.012),(x,y,2.19),led,.003)
    # seats: he sits by the window, one row ahead, rows behind, the other side too
    rows=[-.62-.86*k for k in range(4)]+[.98,1.84]
    for y in rows:
        for x in(0,-.46):seat(x,y,mq,sh,yl,low=y>0)
        for x in(XO+.24,XO+.70):
            if not(cam=='wide' and y>.5):seat(x,y,mq,sh,yl)
    for x,y in((-.72,-.72),(-.72,-2.42),(-1.24,-1.5),(-1.24,.6),(-.72,1.40),(-1.24,-3.0)):
        if cam=='wide' and y>.9:continue
        tube([(x,y,0),(x,y,2.2)],.0165,yl);box((.045,.05,.085),(x,y+.02,1.30),mat('bt%f'%y,(.55,.02,.02),.35),.012);lathe([(0,.0),(.013,0),(.012,.004),(0,.005)],(x,y+.046,1.30),mat('bb%f'%y,(.7,.65,.6),.4),24,(-math.pi/2,0,0))
    for x in(-.72,-1.24):
        tube([(x,L0,1.98),(x,L1,1.98)],.0145,yl)
        for y in np.arange(-2.8,.5,.42):
            box((.028,.004,.16),(x,y,1.89),rub,.001);tube([(x+.045*math.sin(a),y,1.775-.045*math.cos(a)) for a in np.linspace(0,2*math.pi,25)],.0065,mat('hd',(.55,.56,.56),.4) if y<-2.7 else D.materials['hd'])
    water=mat('water',(1,1,1),.0,trans=1);water.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.33
    if cam=='stop':drops(XW-.0005,-.6,1.6,.86,1.83,2600,4,water,90)
    else:drops(XW-.0005,-2.6,2.6,.86,1.83,5200,4,water,170)
    # ---- the street
    rr=random.Random(9);road=mat('road',(.018,.02,.025),.12,bump=.22,bs=4);box((60,90,.05),(30.6,0,-.42),road,0);bd=mat('bld',(.022,.027,.04),.9)
    if cam!='stop':
        for i in range(26):
            y=-42+i*3.4;h=rr.uniform(6,15);x=15+rr.uniform(0,5);box((4,3.3,h),(x+2,y,h/2-.4),bd,0)
            for a in range(3):
                for b in range(int(h/1.7)):
                    if rr.random()<.36:quad(.55,.8,(x-.05,y-1.05+a*1.05,1.9+b*1.6),mat(f'w{i}{a}{b}',(0,0,0),1,emit=rr.choice([(1,.60,.28),(1,.76,.5),(.6,.78,1)]),es=rr.uniform(1.2,3)),(math.pi/2,0,-math.pi/2))
        for i in range(70):x=rr.uniform(4.5,13);y=rr.uniform(-34,34);z=rr.choice((.25,.35,.3,2.6,3.2,3.6,1.6));q=.055+.006*x;lathe([(q*math.sin(a),-q*math.cos(a)) for a in np.linspace(.01,3.13,10)],(x,y,z),mat(f'bk{i}',(0,0,0),1,emit=rr.choice([(1,.42,.10),(1,.06,.03),(1,.52,.20),(1,.62,.30),(.2,.85,.7),(.35,.55,1)]),es=rr.uniform(6,14)),14)
    else:
        # shelter: posts, roof, glass back, bench, lit advert; then a hedge, a wall and windows
        sx=4.7;gm=glassmat('sg',.12,(.8,.9,.9));st=mat('st',(.05,.055,.06),.35,.8);pav=mat('pav',(.05,.052,.058),.16,bump=.3,bs=7);box((6,40,.14),(sx+2.1,0,-.37),pav,.01)
        for y in(-1.5,1.05):box((.07,.07,2.6),(sx+.9,y,.98),st,.008)
        box((1.6,3.0,.07),(sx+.35,-.15,2.30),st,.01);box((.012,2.4,1.75),(sx+.9,-.22,1.15),gm,0);box((.32,1.7,.05),(sx+.62,-.4,.16),mat('bn',(.22,.12,.06),.5),.01);[box((.05,.05,.5),(sx+.62,-.4+e*.7,-.08),st,.005) for e in(-1,1)]
        box((.02,2.7,.03),(sx-.35,-.15,2.255),mat('sl',(0,0,0),1,emit=(1,.86,.66),es=9),0);area((sx+.3,-.15,2.2),(0,0,0),.6,(1,.84,.62),60,2.4)
        A=Vector((sx-.05,.15,1.20));rz=-math.pi/2+math.radians(AD_T);box((1.34,.16,2.04),A,st,.02,(0,0,rz));a=quad(1.20,1.80,A+Matrix.Rotation(rz,3,'Z')@Vector((0,-.084,.02)),mat('ad',(.004,.004,.005),.35),(math.pi/2,0,rz));a.name='phone_screen';a.pass_index=7;box((.12,.12,.5),A+Vector((0,0,-1.2)),st,.01)
        area(A+Matrix.Rotation(rz,3,'Z')@Vector((0,-.14,0)),(math.pi/2,0,rz),1.1,(.70,.84,1),75,1.7)
        box((.3,40,3.4),(sx+3.4,0,1.2),mat('wa',(.055,.04,.038),.9,bump=.4,bs=6),0)
        for i in range(12):
            y=-8+i*1.6
            if rr.random()<.55:quad(.8,1.1,(sx+3.24,y,2.3),mat(f'wn{i}',(0,0,0),1,emit=rr.choice([(1,.60,.28),(1,.76,.5)]),es=rr.uniform(.6,1.6)),(math.pi/2,0,-math.pi/2))
        for i in range(9):lathe([(.05*math.sin(a),-.05*math.cos(a)) for a in np.linspace(.01,3.13,12)],(sx+rr.uniform(1.4,3),rr.uniform(-6,5),rr.choice((2.4,2.9,.4))),mat(f'bk{i}',(0,0,0),1,emit=rr.choice([(1,.42,.10),(1,.52,.20),(.25,.6,1)]),es=8),14)
    # ---- the phone
    R=Matrix((XR,UP,N)).transposed();e=R.to_euler();blk=mat('blk',(.012,.012,.014),.3);box((.0762,.158,.0085),C,blk,.0038,e,5);p=quad(.0708,.1528,C+N*.0047,mat('pscr',(.004,.004,.005),.10),e)
    if cam!='stop':p.name='phone_screen';p.pass_index=7
    tgt=C+Vector((-.02,0,(.17 if face[:4]=='grin' else .125) if cam=='bface' else .10 if cam=='wide' else 0)) if face!='up' else Vector((1.5,.95,1.42))
    person(look=tuple(tgt),lean=3,grip=(C,UP,N),beanie=(.055,.012,.014),beard=False,phones_=False,cache='bus',hair=(.010,.007,.006),skin=(.235,.115,.062),hood=(.46,.235,.022),targets=SHAPE+MOOD[face])
    # ---- light: cold strips above, phone glow on the face, orange from the street
    world((.020,.028,.045),.5)
    dim=1. if cam!='stop' else .35
    for y in(-2.6,-1.0,.6,2.2):area((-.42,y,2.16),(0,0,0),.25,(.80,.92,1),(7.5 if cam!='bface' else 4.5)*dim,1.1);area((-1.42,y,2.16),(0,0,0),.25,(.80,.92,1),7.5*dim,1.1)
    area(C+N*.012,e,.065,(.66,.80,1) if face[:4]!='grin' else (.80,.88,1),(1.5 if cam in('bface','wide') else .55)*(1 if cam!='phone' else .0+.1),.14)
    if cam=='bface':area((-.75,.55,1.75),(math.radians(-48),0,math.radians(-135)+math.pi/2+.4),.5,(1,.80,.62),7.5);area((-.02,.60,1.30),(math.radians(-90),0,math.pi),.10,(.9,.95,1),.5)
    if cam!='stop':area((2.6,-.9,1.9),(0,math.radians(68),math.radians(12)),1.0,(1,.50,.18),70 if cam!='phone' else 40)
AD_T=2.
CAM={'phone':(tuple(C+N*.37+UP*.012),tuple(C-UP*.022),50,3.2),'wide':((-.62,1.92,1.46),(-.12,-.15,1.10),42,2.8),'bface':((-.27,.50,1.075),(.005,-.20,1.160),62,2.6),'stop':((-.75,-.62,1.43),(4.65,.68,1.24),40,2.4)}
if __name__=='__main__':
    import time;t=time.time();name,cam,face,w,h,spp=sys.argv[1:7];w,h=int(w),int(h)
    reset(w,h,int(spp));bpy.context.scene.cycles.transparent_max_bounces=12;bus(cam,face);l,a,le,f=CAM[cam];o=D.objects.get('phone_screen');bpy.context.view_layer.update()
    ey=max((bpy.context.scene['eye_l'],bpy.context.scene['eye_r']),key=lambda q:-(Vector(q)-Vector(l)).length);fd=(o.matrix_world.translation-Vector(l)).length if cam in('phone','stop') else (Vector(ey)-Vector(l)).length*.985;look(l,a,le,f,fd);s=bpy.context.scene;bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wc
    json.dump([[wc(s,s.camera,o.matrix_world@v.co).x*1152,(1-wc(s,s.camera,o.matrix_world@v.co).y)*2048] for v in o.data.vertices],open(f'{name}.quad.json','w'))
    print('built',round(time.time()-t))
    if 'blink' in face:
        e=[wc(s,s.camera,Vector(bpy.context.scene[k])) for k in('eye_l','eye_r')];r=s.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x=min(q.x for q in e)-.09;r.border_max_x=max(q.x for q in e)+.09;r.border_min_y=min(q.y for q in e)-.035;r.border_max_y=max(q.y for q in e)+.045;json.dump([r.border_min_x,1-r.border_max_y,r.border_max_x,1-r.border_min_y],open(f'{name}.box.json','w'));render(f'/home/claude/movie/{name}.png');sys.exit()
    render(f'/home/claude/movie/{name}.png');print(name,'done',round(time.time()-t),'s')
    if w>1000:       # sharp depth and screen mask for the camera move
        s.cycles.use_denoising=False;s.cycles.samples=1;s.cycles.max_bounces=0;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;s.camera.data.dof.use_dof=False;im=s.render.image_settings
        for o_ in list(D.objects):
            if o_.name.startswith('drops') or (o_.type=='MESH' and o_.data.materials and o_.data.materials[0] and o_.data.materials[0].name[:2] in('gl','sg')):o_.hide_render=True      # glass would hide the street from the depth pass
        try:im.media_type='MULTI_LAYER_IMAGE'
        except Exception as e:print(e)
        im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True);import OpenEXR;ch={}
        for p in OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True).parts:ch.update(p.channels)
        g=lambda f:np.array(ch[[c for c in ch if f(c)][0]].pixels,np.float32);z=g(lambda c:'epth' in c or c.endswith('.Z') or c.endswith('.V'));np.save(f'zz_{name}.npy',z);i=[c for c in ch if 'ndex' in c];np.save(f'mm_{name}.npy',(np.array(ch[i[0]].pixels,np.float32)==7).astype(np.uint8)) if i else None
