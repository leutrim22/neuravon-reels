# Film 02 sets: bedroom (phone on the nightstand, face on the pillow) and kitchen table with a laptop.
# python3 ep02_set.py <plate> <cam: phone|bed|side|kface> <mood grey|warm> <eyes open|closed|smile> <w> <h> <samples>
from setb import *
import setb,json,os,sys
from human import person,strands,hairmat,fabric
FACE=[('head/head-oval',.55),('chin/chin-width-decr',.35),('nose/nose-scale-horiz-decr',.35),('cheek/l-cheek-volume-incr',.25),('cheek/r-cheek-volume-incr',.25)]
U='expression/units/caucasian/'
HAIR=(.030,.015,.008);SK=(.50,.275,.18)
def noise(x,y,s):return (np.sin(x*s+2.1*np.sin(y*s*.7+1))+np.sin(y*s*1.3+1.7*np.sin(x*s*.9+2))+.6*np.sin((x+y)*s*1.9+3*np.sin((x-y)*s*.6)))/2.6
def grid(fn,xs,ys,m,name):
    v=[(x,y,fn(x,y)) for y in ys for x in xs];n=len(xs);f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)];me=D.meshes.new(name);me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f));return add(me,name,m)
def digits(txt,loc,h,m,ry=0):
    c=D.curves.new('t','FONT');c.body=txt;c.size=h;c.align_x='CENTER';c.align_y='CENTER';p=os.path.expanduser('~/.fonts/geist-mono-latin-wght-normal.ttf');c.font=D.fonts.load(p);c.offset=.0004;return add(c,'digits',m,loc,(math.pi/2,0,ry))
def bedroom(cam,mood,eyes):
    warm=mood=='warm';wall=mat('wall',(.30,.33,.36),.95,bump=.12,bs=30);wood=mat('wood',(.20,.115,.06),.45,bump=.12,bs=9);blk=mat('blk',(.012,.012,.014),.35);sheet=fabric((.42,.43,.45),'sheet');pil=fabric((.52,.53,.55),'pil');duv=fabric((.10,.15,.20),'duv');fr=mat('fr',(.55,.55,.53),.5)
    box((6,6,.05),(0,0,-.03),mat('fl',(.13,.085,.055),.5,bump=.1,bs=6),0);box((6,.1,3),(0,-1.35,1.5),wall,0)
    # headboard side and window wall
    box((.06,1.8,.72),(.40,-.25,.62),fabric((.17,.15,.14),'hb'),.03,(0,0,0),5)
    for x,w in((-2.1,2.0),(1.95,1.7)):box((w,.1,3),(x,2.2,1.5),wall,0)
    box((2.2,.1,.75),(0,2.2,.375),wall,0);box((2.3,.1,.6),(0,2.2,2.75),wall,0)
    for x in(-1.08,0.12,1.08):box((.06,.08,1.7),(x,2.16,1.6),fr,.004)
    for z in(.77,2.43):box((2.2,.09,.06),(0,2.16,z),fr,.004)
    quad(3,2.4,(0,3.2,1.6),mat('sky',(0,0,0),1,emit=(1,.70,.44) if warm else (.56,.68,.86),es=2.6 if warm else 1.25))
    cur=mat('cur',(.55,.52,.48) if warm else (.36,.40,.45),.9,trans=.0)
    for s,x0 in((-1,-1.2),(1,.62)):
        xs=np.linspace(x0,x0+.62,90);v=[];
        for z in(.12,2.6):v+=[(x,2.02+.035*math.sin(x*52+.7*math.sin(x*17)),z) for x in xs]
        n=90;me=D.meshes.new('cur');me.from_pydata(v,[],[(i,i+1,n+i+1,n+i) for i in range(n-1)]);me.update();me.polygons.foreach_set('use_smooth',[True]*(n-1));add(me,'cur',cur)
    # nightstand
    ny=.86;nz=.50;box((.50,.40,.03),(0,ny,nz-.015),wood,.006);box((.48,.38,.16),(0,ny,nz-.12),wood,.005);[box((.03,.03,.34),(sx*.22,ny+sy*.17,.17),wood,.004) for sx in(-1,1) for sy in(-1,1)]
    # phone on a small charging stand, leaning back, facing the sleeper
    tl=math.radians(20);R=Matrix.Rotation(-tl,3,'X');c=Vector((0,ny-.06,nz+.098));o=box((.0762,.0085,.158),c,blk,.0038,(-tl,0,0),5)
    q=quad(.0708,.1528,c+R@Vector((0,-.0047,0)),mat('pscr',(.004,.004,.005),.10),(math.pi/2-tl,0,0));q.name='phone_screen';q.pass_index=7
    box((.10,.075,.012),(0,ny-.035,nz+.006),mat('st',(.33,.33,.34),.5),.005);box((.06,.008,.10),c+R@Vector((0,.012,-.03)),mat('st2',(.33,.33,.34),.5),.003,(-tl,0,0))
    # clock, glass of water, glasses, book
    box((.098,.04,.052),(.0935,ny+.03,nz+.026),mat('ck',(.05,.05,.055),.45),.010,(0,0,.16),5);D.materials.new('x');digits('7:00',(.0903,ny+.0088,nz+.0265),.034,mat('dg',(0,0,0),1,emit=(1,.33,.12),es=4 if not warm else 3),.16)
    gl=mat('glass',(.95,.97,1),.03,trans=1);lathe([(0,0),(.028,0),(.031,.004),(.035,.115),(.0338,.115),(.0298,.008),(0,.008)],(-.115,ny+.07,nz),gl)
    bk=box((.15,.21,.022),(-.13,ny-.09,nz+.011),mat('bk',(.36,.10,.06),.7),.003,(0,0,.2))
    sp=mat('sp',(.02,.02,.02),.3)
    for s in(-1,1):tube([(-.13+s*.031+.0235*math.cos(a),ny-.11,nz+.0225+.0195+.0195*math.sin(a)) for a in np.linspace(0,2*math.pi,40)],.0012,sp);tube([(-.13+s*.055,ny-.11,nz+.046),(-.13+s*.056,ny+.01,nz+.03)],.0013,sp)
    tube([(-.138,ny-.11,nz+.046),(-.122,ny-.11,nz+.046)],.0012,sp)
    # bed
    M=.40;box((2.2,1.75,.24),(-.72,-.32,.27),sheet,.05,(0,0,0),6);box((2.24,1.8,.16),(-.72,-.32,.10),wood,.01)
    if cam!='phone':
        a0=set(D.objects);ex={'open':[(U+'eye-left-opened-up',.05),(U+'eyebrows-left-inner-up',.35),(U+'eyebrows-right-inner-up',.35)],'closed':[(U+'eye-left-closure',1),(U+'eye-right-closure',1)],'smile':[(U+'eye-left-closure',1),(U+'eye-right-closure',1),(U+'mouth-corner-puller',.8)]}[eyes]
        person(look=(.0,.62,1.19) if eyes!='open' else (.10,.75,1.13),hair=HAIR,skin=SK,hood=(.20,.21,.22),targets=FACE+ex,beard=True,phones_=False,cache='desk',hooded=False)
        e=D.objects.new('lie',None);bpy.context.collection.objects.link(e)
        for ob in set(D.objects)-a0-{e}:
            if ob.parent is None:ob.parent=e
        e.rotation_euler=(0,math.pi/2,0);e.location=(-1.245,.16,.625)
        # pillow with a dent under the head
        n=70;xs=np.linspace(-1,1,n);v=[];f=[]
        for side in(1,-1):
            for y in xs:
                for x in xs:
                    r=max(0,(1-abs(x)**3.2))**.55*max(0,(1-abs(y)**3.4))**.55;X=.02+.215*x*(1-.05*y*y);Y=-.03+.35*y*(1-.06*x*x);h=r*(.105 if side>0 else -.045)
                    if side>0:h-=.060*math.exp(-((X-.0)/.13)**2-((Y-.03)/.16)**2);h+=r*.007*float(noise(X,Y,24))+r*.006*math.sin(60*math.hypot(X,Y-.03)+4*math.atan2(Y-.03,X))*math.exp(-((math.hypot(X,Y-.03)-.19)/.06)**2)
                    v.append((X,Y,M+.05+h))
        for k in(0,1):
            for j in range(n-1):
                for i in range(n-1):q_=k*n*n+j*n+i;t=(q_,q_+1,q_+n+1,q_+n);f.append(t if k==0 else t[::-1])
        me=D.meshes.new('pillow');me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f));p=add(me,'pillow',pil);s=p.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1
        # duvet: real cloth dropped on a simple stand-in for the body
        cf='/home/claude/movie/cloth_duvet.npz'
        if not os.path.exists(cf):
            col=[];tm=mat('tmp',(1,0,0))
            def cap(a,b,r):
                a,b=Vector(a),Vector(b);o_=lathe([(0,-r)]+[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(-1.4,0,7)]+[(r*math.cos(t),(b-a).length+r*math.sin(t)) for t in np.linspace(0,1.4,7)]+[(0,(b-a).length+r)],a,tm,24);o_.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();col.append(o_)
            cap((-.27,-.17,M+.20),(-.75,-.24,M+.17),.205);cap((-.72,-.2,M+.18),(-.74,.20,M+.17),.12);cap((-.74,.2,M+.15),(-1.18,.12,M+.12),.085);cap((-.28,-.05,M+.38),(-.42,.18,M+.26),.06);cap((-.40,.15,M+.2),(-.42,.28,M+.16),.055)
            col.append(box((2.2,1.75,.1),(-.72,-.32,M-.05),tm,0))
            for o_ in col:o_.modifiers.new('c','COLLISION');o_.collision.thickness_outer=.02;o_.collision.cloth_friction=40
            xs=np.linspace(-.205,-1.75,120);ys=np.linspace(-1.15,.72,140);pr=lambda x,y:M+.035+(.43-.12*min(1,max(0,(-.3-x)/.5)))*math.exp(-abs((y+.15)/(.30+.12*min(1,max(0,(-.35-x)/.4))))**3.2)+.012*float(noise(x,y,14))*min(1,(-.2-x)*4);g=grid(pr,xs,ys,duv,'duvet');pg=g.modifiers and 0;vg_=g.vertex_groups.new(name='pin');vg_.add(list(i for i in range(len(g.data.vertices)) if i%120<2),1,'REPLACE');c_=g.modifiers.new('cl','CLOTH');cs=c_.settings;cs.quality=6;cs.mass=.9;cs.tension_stiffness=12;cs.compression_stiffness=8;cs.shear_stiffness=5;cs.bending_stiffness=1.6;cs.shrink_min=-.06;cs.air_damping=2;cs.vertex_group_mass='pin';c_.collision_settings.friction=30;c_.collision_settings.distance_min=.012;c_.collision_settings.use_self_collision=False;sc=bpy.context.scene;c_.point_cache.frame_end=60
            for i in range(1,61):sc.frame_set(i);bpy.context.view_layer.update()
            me=D.meshes.new_from_object(g.evaluated_get(bpy.context.evaluated_depsgraph_get()));np.savez_compressed(cf,v=np.array([a.co[:] for a in me.vertices],np.float32),f=np.array([list(p_.vertices) for p_ in me.polygons],np.int32))
            for o_ in col+[g]:D.objects.remove(o_)
        z=np.load(cf);me=D.meshes.new('duvet');me.from_pydata(z['v'].tolist(),[],z['f'].tolist());me.update();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));g=add(me,'duvet',duv);s=g.modifiers.new('sm','SMOOTH');s.factor=.5;s.iterations=3;s=g.modifiers.new('so','SOLIDIFY');s.thickness=.032;s.offset=1;s=g.modifiers.new('b','BEVEL');s.width=.012;s.segments=3;s=g.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1
    world((.10,.13,.17) if not warm else (.15,.13,.12),.8 if cam=='phone' else .35)
    kc=(1,.89,.76) if warm else (.62,.77,1)
    area((.0,2.0,1.65),(-math.pi/2+.25,0,0),1.9,kc,((95 if warm else 52) if cam=='phone' else 30 if warm else 9),1.5)
    if cam=='phone':area((-.5,-.2,1.3),(.9,0,-.45),.9,kc,3.2 if not warm else 4.5)
    else:
        if not warm:area((0,ny-.09,nz+.10),(math.pi/2+.12,0,math.pi),.11,(.55,.75,1),3.2,.17)
        area((1.05,.75,1.25),(.35,1.05,.5),.8,kc,26 if warm else 17)
CAMS={'phone':((-.05,.20,.722),(.026,.80,.574),82,5.0),'bed':((-.02,1.02,.90),(-.055,.05,.580),57,2.8)}
def kitchen(cam,mood,eyes):
    wall=mat('wall',(.33,.36,.36),.9,bump=.15,bs=26);tile=mat('tile',(.52,.55,.54),.18);wood=mat('wood',(.24,.14,.075),.4,bump=.12,bs=9);blk=mat('blk',(.014,.014,.016),.4);al=mat('al',(.42,.43,.45),.34,.9);cabm=mat('cab',(.07,.115,.11),.5);br=mat('br',(.55,.36,.14),.3,1)
    box((7,7,.05),(0,0,-.03),mat('fl',(.16,.12,.09),.5,bump=.1,bs=6),0)
    # table
    box((1.25,.72,.034),(0,.42,.736),wood,.008);[box((.05,.05,.72),(sx*.55,.42+sy*.29,.36),wood,.006) for sx in(-1,1) for sy in(-1,1)]
    # laptop
    ly=.155;box((.325,.225,.013),(0,ly,.7605),al,.0055,(0,0,0),5);kb=mat('key',(.02,.02,.022),.5);box((.285,.105,.0015),(0,ly+.035,.7672),mat('well',(.05,.05,.053),.6),0)
    for r in range(5):
        for c in range(14):box((.0165,.0165,.0022),(-.130+c*.02,ly-.006+r*.0202,.7685),kb,.0008)
    box((.105,.066,.0008),(0,ly-.066,.7672),mat('pad',(.36,.37,.39),.3,.8),.0003)
    tl=math.radians(17);R=Matrix.Rotation(-tl,3,'X');h=Vector((0,ly+.112,.769));c=h+R@Vector((0,0,.108));box((.325,.006,.215),c,al,.0025,(-tl,0,0),4);box((.318,.0012,.208),c+R@Vector((0,-.0032,0)),blk,0,(-tl,0,0))
    q=quad(.304,.190,c+R@Vector((0,-.0042,.002)),mat('ls',(.004,.004,.005),.22),(math.pi/2-tl,0,0));q.name='phone_screen';q.pass_index=7
    # mug, plate, bowl of oranges
    cup=mat('mug',(.55,.17,.08),.35);mx,my=.265,.30;lathe([(0,0),(.034,0),(.040,.006),(.041,.085),(.038,.087),(.036,.082),(.035,.012),(0,.01)],(mx,my,.753),cup);lathe([(0,0),(.0355,0)],(mx,my,.822),mat('cof',(.02,.009,.004),.08));tube([(mx+.041+.027*math.sin(a),my,.796+.027*math.cos(a)) for a in np.linspace(.25,math.pi-.25,16)],.0052,cup)
    lathe([(0,0),(.05,0),(.10,.045),(.125,.075),(.120,.076),(.094,.048),(.046,.008),(0,.008)],(-.42,.55,.753),mat('bowl',(.58,.57,.53),.3));og=mat('or',(.75,.22,.02),.45,bump=.3,bs=260)
    for i,(x,y,z) in enumerate(((-.46,.53,.81),(-.385,.55,.812),(-.42,.60,.81),(-.425,.548,.865))):lathe([(.037*math.sin(a),-.036*math.cos(a)) for a in np.linspace(.001,3.14,20)],(x,y,z),og,32,(i,.4*i,0))
    # window wall in front of him (y=1.7) and kitchen run behind (y=-2.2)
    for x,w in((-2.3,2.2),(2.1,2.2)):box((w,.1,3),(x,1.75,1.5),wall,0)
    box((2.4,.1,.95),(-.1,1.75,.47),wall,0);box((2.4,.1,.5),(-.1,1.75,2.75),wall,0);fr=mat('fr',(.6,.6,.58),.5)
    for x in(-1.2,-.1,1.0):box((.055,.08,1.6),(x,1.71,1.72),fr,.004)
    for z in(.96,2.5):box((2.25,.12,.05),(-.1,1.70,z),fr,.004)
    lf=mat('leaf',(.05,.14,.06),.5)
    for px in(-.75,.55):
        lathe([(0,0),(.05,0),(.062,.10),(.055,.10),(.045,.02),(0,.02)],(px,1.62,.985),mat('pot%f'%px,(.35,.18,.11),.8));random.seed(3)
        for i in range(26):
            a=i*2.4;L=.09+.09*random.random();tube([(px,1.62,1.07),(px+.35*L*math.cos(a),1.62+.35*L*math.sin(a),1.07+L*.8),(px+L*math.cos(a),1.62+.7*L*math.sin(a),1.07+L*1.0)],.0022,lf);lathe([(0,-.02),(.013,-.005),(.012,.008),(0,.024)],(px+L*math.cos(a),1.62+.7*L*math.sin(a),1.07+L),lf,10,(random.random()*2,random.random()*2,0))
    quad(3.4,2.6,(0,3.4,1.7),mat('sky',(0,0,0),1,emit=(.60,.71,.86),es=1.35))
    body=mat('bld',(.1,.1,.1),1,emit=(.50,.60,.74),es=.62)
    for i in range(9):box((.5,.3,1.1+.5*math.sin(i*2.3)),(-1.7+i*.42,3.2,.75),body,0)
    box((7,.1,3),(0,-2.55,1.5),wall,0);box((3.4,.02,.6),(0,-2.49,1.18),tile,0);box((3.4,.6,.88),(0,-2.2,.44),cabm,.01);box((3.44,.63,.035),(0,-2.2,.90),mat('ct',(.45,.42,.38),.3),.005)
    for x in(-1.3,-.45,.4,1.25):box((.8,.35,.65),(x,-2.36,1.85),cabm,.008);tube([(x+.3,-2.17,1.58),(x+.3,-2.17,1.72)],.006,br)
    lathe([(0,0),(.08,0),(.085,.02),(.065,.16),(.03,.19),(0,.2)],(.55,-2.1,.92),mat('ket',(.5,.12,.07),.3));tube([(.55-.06,-2.1,1.10),(.55-.05,-2.1,1.19),(.55+.05,-2.1,1.19),(.55+.06,-2.1,1.10)],.008,blk)
    for i in range(5):lathe([(0,0),(.04,0),(.04,.13-.015*i),(0,.13-.015*i)],(-.9+i*.12,-2.15,.92),mat('jar%d'%i,random.choice([(.5,.35,.16),(.35,.2,.1),(.55,.5,.4)]),.4))
    lathe([(.02,.14),(.05,.12),(.14,0),(.136,0),(.046,.11)],(-.75,-1.6,1.86),br);lathe([(.03*math.sin(a),-.03*math.cos(a)) for a in np.linspace(.001,3.14,14)],(-.75,-1.6,1.87),mat('blb',(0,0,0),1,emit=(1,.62,.3),es=22),16);tube([(-.75,-1.6,2.0),(-.75,-1.6,3)],.004,blk)
    # chair back
    for x in(-.17,.17):tube([(x,-.60,0),(x,-.62,.45),(x*.98,-.67,.86)],.014,wood)
    for z in(.62,.72,.82):box((.36,.014,.045),(0,-.645-.0*z,z),wood,.004,(-.12,0,0))
    box((.42,.42,.03),(0,-.41,.45),wood,.01)
    person(look=(0,.42,1.03),hair=HAIR if cam=='kface' else (.006,.003,.002),skin=SK,hood=(.21,.062,.032),targets=FACE+([(U+'eyebrows-left-down',.35),(U+'eyebrows-right-down',.35),(U+'eye-left-opened-up',.35),(U+'eye-right-opened-up',.35)]),beard=True,phones_=False,cache='desk',hooded=False,specs=mat('sp',(.02,.018,.016),.3))
    world((.12,.15,.18),.7);area((-.1,1.62,1.75),(-math.pi/2+.15,0,0),2.1,(.70,.82,1),34,1.4);area((-1.9,-.3,2.0),(.0,-1.0,0),1.1,(.75,.85,1),6)
    area((0,ly+.13,.90),(-math.pi/2-.2,0,0),.28,(.62,.75,1),1.3,.18);area((-.75,-1.6,1.8),(0,0,0),.25,(1,.6,.3),14)
CAMK={'side':((-.50,-.72,1.30),(.035,.30,.93),50,3.2),'kface':((-.42,.58,1.17),(.0,-.165,1.18),62,2.8)}
def build(cam,mood,eyes):return bedroom(cam,mood,eyes) if cam in CAMS else kitchen(cam,mood,eyes)
def camera(cam):
    l,a,le,f=(CAMS if cam in CAMS else CAMK)[cam];o=D.objects.get('phone_screen');bpy.context.view_layer.update();fd=None
    if cam=='kface':fd=(Vector(bpy.context.scene['eye_l'])-Vector(l)).length*.985
    if cam in('phone','side'):fd=(o.matrix_world.translation-Vector(l)).length
    look(l,a,le,f,fd)
if __name__=='__main__':
    import time;t=time.time();name,cam,mood,eyes,w,h,spp=sys.argv[1:8];w,h=int(w),int(h)
    reset(w,h,int(spp));build(cam,mood,eyes);camera(cam);s=bpy.context.scene;bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wc
    o=D.objects.get('phone_screen');json.dump([[wc(s,s.camera,o.matrix_world@v.co).x*1152,(1-wc(s,s.camera,o.matrix_world@v.co).y)*2048] for v in o.data.vertices],open(f'{name}.quad.json','w'))
    print('built',round(time.time()-t));render(f'/home/claude/movie/{name}.png');print(name,'done',round(time.time()-t),'s')
    if w>1000:       # sharp depth and screen mask for the camera move
        s.cycles.use_denoising=False;s.cycles.samples=1;s.cycles.max_bounces=0;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;s.camera.data.dof.use_dof=False;im=s.render.image_settings
        try:im.media_type='MULTI_LAYER_IMAGE'
        except Exception as e:print(e)
        im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True);import OpenEXR;ch={}
        for p in OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True).parts:ch.update(p.channels)
        g=lambda f:np.array(ch[[c for c in ch if f(c)][0]].pixels,np.float32);z=g(lambda c:'epth' in c or c.endswith('.Z') or c.endswith('.V'));np.save(f'zz_{name}.npy',z);i=[c for c in ch if 'ndex' in c];print(list(ch));np.save(f'mm_{name}.npy',(np.array(ch[i[0]].pixels,np.float32)==7).astype(np.uint8)) if i else None
