# Film 09 set: a wedding photographer's darkroom. Red safelight, or the white ceiling light. She: short curls, sage sweater, dark apron.
# python3 ep09_set.py <plate> <cam: tray|line|wide|face|phone|couple> <light red|white> <face calm|cold|smile[_blink|_blinkhalf]> <w> <h> <samples> [x0,y0,x1,y1]
from setb import *
import setb,json,os,sys
from human import person,fabric
from ep04_set import C,N,UP,XR
U='expression/units/caucasian/'
SHAPE=[('head/head-oval',.45),('nose/nose-scale-horiz-incr',.22),('mouth/mouth-lowerlip-volume-incr',.55),('mouth/mouth-upperlip-volume-incr',.5),('neck/neck-scale-horiz-decr',.4),('neck/neck-scale-depth-decr',.3),('torso/torso-scale-horiz-decr',.4)]+[(f'armslegs/{s}-{p}arm-scale-{a}-decr',.5) for s in 'lr' for p in('upper','lower') for a in('horiz','depth')]+[(f'eyes/{s}-eye-scale-incr',.14) for s in 'lr']
OP=lambda v:[(U+'eye-left-opened-up',v),(U+'eye-right-opened-up',v)]
MOOD={'calm':OP(.3),'cold':[(U+'eyebrows-left-inner-up',.65),(U+'eyebrows-right-inner-up',.65),(U+'mouth-depression',.14),(U+'mouth-open',.05)]+OP(.5),'smile':[(U+'mouth-corner-puller',.66),(U+'eyebrows-left-up',.12),(U+'eyebrows-right-up',.12)]+OP(.34)}
for k in list(MOOD):
    for q,w_ in(('_blink',1),('_blinkhalf',.52)):MOOD[k+q]=[(n,w) for n,w in MOOD[k] if 'opened-up' not in n]+[(U+'eye-left-closure',w_),(U+'eye-right-closure',w_)]
DZ=.753;TX,TY=.0,.235;PWD,PHT=.192,.262      # bench height, tray centre, paper size
BY=-1.25;PC_=Vector((.80,.22,DZ+.0075));PA=.035
PR=[]
def paper(w,h,loc,rot,k):
    q=quad(w,h,loc,D.materials.get('paper') or mat('paper',(.80,.80,.78),.32),rot);q.name=f'print{k}';q.pass_index=20+k;PR.append(q);return q
def peg(x,y,z,m,rz=0):
    for s in(-1,1):box((.010,.006,.056),(x,y+s*.0045,z),m,.0015,(s*.07,0,rz))
def bottle(x,y,z,h,r,m,cap,lab):
    lathe([(0,0),(r,0),(r,h*.68),(r*.86,h*.76),(r*.36,h*.86),(r*.36,h*.95),(0,h*.95)],(x,y,z),m,40);lathe([(r*.42,h*.93),(r*.42,h*1.03),(0,h*1.03)],(x,y,z),cap,24);lathe([(r*1.012,h*.20),(r*1.012,h*.56)],(x,y,z),lab,40)
def tray(x,y,m,w=.27,d=.35,liq=True,lm=None):
    z=DZ;h=.048;t=.004;box((w,d,.005),(x,y,z+.0035),m,.002)
    for s in(-1,1):
        box((t,d+.02,h),(x+s*(w/2+.006),y,z+h/2),m,.0015,(0,s*.16,0));box((w+.02,t,h),(x,y+s*(d/2+.006),z+h/2),m,.0015,(-s*.16,0,0))
        box((.016,d+.05,.005),(x+s*(w/2+.017),y,z+h),m,.002);box((w+.05,.016,.005),(x,y+s*(d/2+.017),z+h),m,.002)
    if liq:quad(w+.010,d+.010,(x,y,z+.022),lm,(0,0,0))
def liquid():
    m=D.materials.new('liq');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();a=nt.nodes.new('ShaderNodeBsdfTransparent');a.inputs[0].default_value=(.93,.92,.90,1);g=nt.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.04;x=nt.nodes.new('ShaderNodeMixShader');fr=nt.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.33;o=nt.nodes.new('ShaderNodeOutputMaterial');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=16;n.inputs['Detail'].default_value=2;b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.35;b.inputs['Distance'].default_value=.004;co=nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(co.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],g.inputs['Normal']);nt.links.new(fr.outputs[0],x.inputs[0]);nt.links.new(a.outputs[0],x.inputs[1]);nt.links.new(g.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);return m
def apron(m):      # cut from the simulated sweater: bib, neck straps, skirt
    import bmesh
    for ob in [o for o in D.objects if o.name.startswith('hoodie')]:
        dg=bpy.context.evaluated_depsgraph_get();me=D.meshes.new_from_object(ob.evaluated_get(dg));bm=bmesh.new();bm.from_mesh(me);zt=1.0
        ZT=.985;cut=[((x,0,0),(1,0,0)) for x in(-.125,.125,-.100,.100,-.072,.072)]+[((0,0,ZT),(0,0,1))]
        for co,no in cut:bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no)
        bm.normal_update();cy=sum(v.co.y for v in bm.verts)/len(bm.verts);kill=[]
        for f in bm.faces:
            c=f.calc_center_median();ax=abs(c.x);ok=(ax<.125 and c.z<ZT and f.normal.y>-.05 and c.y>cy-.02) or (.072<ax<.100 and c.z>=ZT)
            if not ok:kill.append(f)
        bmesh.ops.delete(bm,geom=kill,context='FACES')
        for v in bm.verts:v.co+=v.normal*.0085
        bm.to_mesh(me);bm.free();me.materials.clear();o=add(me,'apron',m);s=o.modifiers.new('s','SMOOTH');s.factor=.5;s.iterations=6;q=o.modifiers.new('q','SOLIDIFY');q.thickness=.0035;q.offset=1;return
def room(cam,light,mood):
    red=light=='red';rr=random.Random(9);wall=mat('wall',(.30,.29,.27),.9,bump=.10,bs=18);wood=mat('wood',(.26,.15,.075),.45,bump=.10,bs=9);blk=mat('blk',(.014,.014,.016),.35);st=mat('st',(.46,.46,.47),.3,.95);wh=mat('wh',(.72,.71,.68),.35);cap=mat('cap',(.02,.02,.02),.4);pg=mat('pg',(.52,.34,.17),.6);amb=mat('amb',(.16,.055,.012),.12)
    box((6,.08,3),(0,BY-.04,1.4),wall,0);box((6,6,.05),(0,.8,-.03),mat('fl',(.10,.10,.10),.6),0);box((6,6,.05),(0,.8,2.7),wall,0);[box((.08,6,3),(s*1.9,.8,1.4),wall,0) for s in(-1,1)]
    # bench, three trays, tongs
    box((2.6,.66,.04),(0,.33,DZ-.02),mat('bench',(.20,.20,.205),.35),.004);box((2.5,.04,.70),(0,.60,.37),wood,.004)
    lm=liquid();tm=[mat('t0',(.085,.095,.105),.30),mat('t1',(.62,.14,.10),.35),mat('t2',(.10,.22,.36),.35)]
    tray(TX,TY,tm[0],lm=lm);tray(TX+.42,TY,tm[1],lm=lm);tray(TX-.42,TY,tm[2],lm=lm)
    for x,a in((TX+.42,.5),(TX-.42,-.4)):[tube([(x-.05+s*.006,TY-.20,DZ+.055),(x+.03*a+s*.003,TY-.02,DZ+.05),(x+.06*a,TY+.12,DZ+.03)],.0028,st) for s in(-1,1)]
    paper(PWD,PHT,(TX+.004,TY+.004,DZ+.0085),(0,0,.035),0)
    # wall: shelf with bottles, red safelight, clock-like timer, enlarger
    for z in(1.24,):
        box((1.5,.20,.028),(.72,BY+.10,z),wood,.004)
        for i in range(8):h=rr.uniform(.17,.27);bottle(.10+i*.165,BY+.10,z+.014,h,rr.uniform(.036,.050),amb if i%3 else wh,cap,wh if i%3 else blk)
    x=-1.22;box((.40,.40,.03),(x,BY+.32,.86),wood,.005);tube([(x,BY+.14,.87),(x,BY+.14,1.75)],.022,st);box((.16,.20,.20),(x,BY+.30,1.55),blk,.02,(0,0,0),5);lathe([(.055,0),(.075,.10),(.075,.22),(.04,.28),(0,.29)],(x,BY+.30,1.62),blk,40);lathe([(.035,0),(.045,.05),(.045,.07)],(x,BY+.30,1.38),st,32);box((.9,.5,.86),(x,BY+.28,.42),wood,.005)
    sl=mat('sl',(.02,.0,.0),.3,emit=(1,.035,.012),es=9 if red else .25);sx,sz=.62,1.86;lathe([(0,.0),(.085,.004),(.085,.03),(.10,.05),(.06,.10),(0,.11)],(sx,BY+.14,sz),blk,48,(-math.pi/2,0,0));o=lathe([(0,.0),(.078,.0)],(sx,BY+.145,sz),sl,48,(-math.pi/2,0,0));tube([(sx,BY+.05,sz),(sx,BY+.05,2.6)],.006,blk)
    # the line of prints behind her
    if cam not in('line','phone'):
        ly=-.74;lz=1.735;tube([(-1.9+.1*i,ly,lz-.018*math.sin(math.pi*i/38)) for i in range(39)],.0016,wh)
        for k,(x,a) in enumerate(((.46,.03),(.20,-.05),(-.20,.04),(-.47,-.03),(-.74,.05),(.73,-.04))):
            z=lz-.012-PHT*.42;paper(PWD*.88,PHT*.88,(x,ly+.002,z-.012),(math.pi/2,0,math.pi+a),k+1);peg(x-.04,ly,lz-.010,pg);peg(x+.04,ly,lz-.010,pg)
    elif cam=='line':
        ly=-.30;lz=1.36;tube([(-1.9+.1*i,ly,lz) for i in range(39)],.0014,wh)
        for k,(x,a) in enumerate(((.232,.10),(0,-.03),(-.232,-.10))):paper(PWD,PHT,(x,ly+.002,lz-.018-PHT/2+.006),(math.pi/2,0,math.pi+a),k+1);peg(x-.055,ly,lz-.004,pg);peg(x+.055,ly,lz-.004,pg)
    if cam=='phone':      # the phone on the bench, on top of other people's papers
        pc=PC_;box((.0762,.158,.0085),pc,blk,.0038,(0,0,PA),5);p=quad(.0708,.1528,pc+Vector((0,0,.0047)),mat('pscr',(.004,.004,.005),.10),(0,0,PA));p.name='phone_screen';p.pass_index=7
        for k,(x,y,a_) in enumerate(((-.095,.075,.22),(.10,.035,-.17),(-.075,-.150,-.10),(.105,-.165,.14))):paper(PWD*.80,PHT*.80,(pc.x+x,pc.y+y,DZ+.0008+.0006*k),(0,0,a_),k+1)
    if cam not in('line','phone'):
        kw=dict(female=True,curly=.052,beard=False,phones_=False,hooded=False,hair=(.020,.010,.007),skin=(.36,.190,.118),lips=(.30,.095,.085),hood=(.17,.235,.175),targets=SHAPE+MOOD[mood])
        if 1:
            lk={'tray':(TX,TY,DZ),'wide':(.0,.62,.95),'face':(.10,.42,1.02)}[cam]
            if mood.startswith('smile'):lk=(.10,.62,1.12)
            person(look=lk,lean=7 if cam!='face' else 5,hands=((TX-.168,.085,.838),(TX+.168,.085,.838)),cache='dark',**kw);cam!='tray' and apron(mat('apr',(.030,.038,.055),.85,bump=.2,bs=700))
    # light
    R=(1,.040,.014)
    if red:
        world((.35,.012,.006),.10)
        area((sx,BY+.20,sz-.02),(math.radians(68),0,math.pi),.16,R,{'wide':34,'face':16,'tray':20,'line':20,'phone':20}[cam])
        area((-.75,1.35,2.15),(math.radians(-42),0,math.radians(-28)),.35,R,{'wide':48,'face':22,'tray':26,'line':30,'phone':20}[cam]);area((.1,.30,2.55),(0,0,0),.5,R,{'wide':18,'face':5,'tray':16,'line':8,'phone':8}[cam])
        if cam=='face':area((TX,TY,DZ+.06),(math.pi,0,0),.25,(1,.09,.03),2.4);area((.30,.62,1.22),(math.radians(-88),0,math.radians(154)-math.pi),.07,(1,.20,.10),.5)
    else:
        world((.80,.90,1.),.22);area((0,.25,2.62),(0,0,0),.25,(.90,.97,1),52 if cam!='phone' else 34,1.4);area((-1.2,1.6,1.9),(math.radians(-50),0,math.radians(-35)),.8,(.92,.97,1),16)
        if cam=='phone':area((PC_.x-.25,.75,1.3),(math.radians(-40),0,0),.3,(1,.93,.84),3)
def couple():      # photo 0412: bride and groom, forehead to forehead, light behind them
    world((.92,.90,.86),.55);bk=quad(9,6,(0,-3.2,1.2),mat('bg',(0,0,0),1,emit=(1,.96,.90),es=.55),(math.pi/2,0,math.pi));rr=random.Random(3)
    for i in range(44):lathe([(.13*math.sin(a),-.13*math.cos(a)) for a in np.linspace(.01,3.13,14)],(rr.uniform(-1.7,1.7),-2.8+rr.uniform(-.2,.2),rr.uniform(.4,2.4)),mat(f'bo{i}',(0,0,0),1,emit=(1,.95,.88),es=rr.uniform(.4,2.2)),18)
    lf=mat('lf',(.12,.15,.10),.8)
    def who(M,**k):
        a=set(D.objects);person(look=(0,.42,1.115 if k.get('female') else 1.07),lean=4,beard=not k.get('female'),phones_=False,hooded=False,hands=((-.10,.0,.70),(.10,.0,.70)),**k)
        if k.get('female'):
            s=bpy.context.scene;e=(np.array(s['eye_l'])+np.array(s['eye_r']))/2;V_=mat('veil',(.92,.91,.89),.7);V_.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.26;v=[];f=[];nu,nv=60,30
            for j in range(nv):
                t=j/(nv-1)
                for i in range(nu):a_=math.pi*(.98+1.04*i/(nu-1));r_=.092+.075*t+.010*math.sin(a_*13)*t;v.append((e[0]+r_*math.cos(a_)*1.0,e[1]-.092+.006*math.sin(t*8)+r_*math.sin(a_)*1.05-.03*t,e[2]+.105-.46*t**1.25))
            f=[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)];me=D.meshes.new('veil');me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f));add(me,'veil',V_)
            for i in range(9):a_=math.pi*(1.02+.96*i/8);p=(e[0]+.088*math.cos(a_),e[1]-.075+.088*math.sin(a_),e[2]+.100+.006*(i%2));lathe([(0,-.010),(.013,-.004),(.017,.006),(.009,.011),(0,.008)],p,mat(f'fw{i}',(.86,.84,.80),.6),14,(rr.uniform(-.6,.6),rr.uniform(-.6,.6),0))
        bpy.context.view_layer.update()
        for o in set(D.objects)-a:o.matrix_world=M@o.matrix_world
    G=.045
    who(Matrix.Translation((-.155,0,0))@Matrix.Rotation(math.radians(90),4,'Z'),female=True,updo=True,hair=(.05,.026,.014),skin=(.60,.38,.29),lips=(.42,.14,.13),hood=(.78,.77,.75),gold=mat('gold',(.8,.6,.3),.25,1),cache='shop',targets=[(n,w) for n,w in SHAPE if 'nose' not in n and 'lip' not in n]+MOOD['smile_blinkhalf'])
    who(Matrix.Translation((.143,0,-.015))@Matrix.Rotation(math.radians(-90),4,'Z'),hair=(.03,.018,.011),skin=(.50,.30,.21),hood=(.030,.033,.045),cache='bus',targets=MOOD['smile_blinkhalf'])
    area((0,-1.6,2.2),(math.radians(50),0,math.pi),1.2,(1,.95,.86),60);area((-.6,1.8,1.6),(math.radians(-75),0,math.radians(-15)),1.6,(1,.98,.95),24)
CAM={'tray':((.0,-.055,1.36),(.0,.205,DZ),40,4.5),'wide':((.02,2.02,1.40),(-.01,-.25,1.215),50,3.2),'face':((.34,.60,1.15),(.012,-.17,1.165),58,2.8),'phone':((PC_.x,PC_.y-.035,DZ+.42),(PC_.x,PC_.y-.012,DZ),64,4),'line':((-.05,.55,1.20),(.0,-.30,1.165),44,2.8),'couple':((0,1.55,1.24),(0,0,1.228),92,2.8)}
if __name__=='__main__':
    import time;t=time.time();name,cam,light,mood,w,h,spp=sys.argv[1:8];w,h=int(w),int(h)
    reset(w,h,int(spp));couple() if cam=='couple' else room(cam,light,mood);l,a,le,f=CAM[cam];s=bpy.context.scene;bpy.context.view_layer.update();L=Vector(l);o=D.objects.get('phone_screen')
    if cam in('wide','face'):e=max((s['eye_l'],s['eye_r']),key=lambda q:-(Vector(q)-L).length);fd=(Vector(e)-L).length*(.985 if cam=='face' else 1)
    else:fd=(Vector(a)-L).length
    look(l,a,le,f,fd);bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wc
    P=lambda ob:[[wc(s,s.camera,ob.matrix_world@v.co).x*1152,(1-wc(s,s.camera,ob.matrix_world@v.co).y)*2048] for v in ob.data.vertices]
    if o:json.dump(P(o),open(f'{name}.quad.json','w'))
    if PR:json.dump([P(q) for q in PR],open(f'{name}.prints.json','w'))
    print('built',round(time.time()-t));r=s.render;bd=None
    if 'blink' in mood:e=[wc(s,s.camera,Vector(s[k])) for k in('eye_l','eye_r')];bd=(min(q.x for q in e)-.09,min(q.y for q in e)-.035,max(q.x for q in e)+.09,max(q.y for q in e)+.045)
    if len(sys.argv)>8:bd=[float(x) for x in sys.argv[8].split(',')]
    if bd:r.use_border=True;r.use_crop_to_border=False;r.border_min_x=max(0,bd[0]);r.border_min_y=max(0,bd[1]);r.border_max_x=min(1,bd[2]);r.border_max_y=min(1,bd[3]);json.dump([r.border_min_x,1-r.border_max_y,r.border_max_x,1-r.border_min_y],open(f'{name}.box.json','w'))
    render(f'/home/claude/movie/{name}.png');print(name,'done',round(time.time()-t),'s')
    if cam!='couple' and not bd:
        r.use_border=False;s.cycles.use_denoising=False;s.cycles.samples=1;s.cycles.max_bounces=0;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;s.camera.data.dof.use_dof=False;im=s.render.image_settings
        for q in D.objects:
            if q.data and getattr(q.data,'materials',None) and any(m and m.name=='liq' for m in q.data.materials):q.hide_render=True
        try:im.media_type='MULTI_LAYER_IMAGE'
        except Exception as e:print(e)
        im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True);import OpenEXR;ch={}
        for p in OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True).parts:ch.update(p.channels)
        g=lambda f:np.array(ch[[c for c in ch if f(c)][0]].pixels,np.float32);z=g(lambda c:'epth' in c or c.endswith('.Z') or c.endswith('.V'));np.save(f'zz_{name}.npy',z);i=[c for c in ch if 'ndex' in c];ix=np.array(ch[i[0]].pixels,np.float32).astype(np.uint8);np.save(f'mm_{name}.npy',(ix==7).astype(np.uint8) if cam=='phone' else ix);np.save(f'ix_{name}.npy',ix)
