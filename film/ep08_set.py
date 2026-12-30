# Film 08 set: a small guesthouse in the snow before sunrise. The keeper: grey hair, full beard, red jumper, round glasses.
# python3 ep08_set.py <plate> <cam: wide|face|phone|hall> <state> <w> <h> <samples> [x0,y0,x1,y1: only this part, from the bottom left]
#   wide, face, phone: cold | smile [_blink | _blinkhalf]      hall: empty | man (his figure at the far end, against the window)
from setb import *
import setb,json,os,sys
from human import person,fabric
from ep04_set import C,N,UP,XR,glassmat
U='expression/units/caucasian/'
SHAPE=[('macrodetails/caucasian-male-old',.62),('macrodetails/caucasian-male-young',-.62),('head/head-round',.25),('nose/nose-scale-horiz-incr',.25)]+[(f'eyes/{s}-eye-{k}-incr',.45) for s in 'lr' for k in('height1','height2','height3')]+[(f'eyes/{s}-eye-scale-incr',.12) for s in 'lr']
OP=lambda v:[(U+'eye-left-opened-up',v),(U+'eye-right-opened-up',v)]
MOOD={'cold':[(U+'eyebrows-left-inner-up',.6),(U+'eyebrows-right-inner-up',.6),(U+'mouth-open',.06)]+OP(.6),
 'smile':[(U+'mouth-corner-puller',.70),(U+'eyebrows-left-up',.10),(U+'eyebrows-right-up',.10)]+OP(.35)}
for k in list(MOOD):
    for q,w_ in(('_blink',1),('_blinkhalf',.52)):MOOD[k+q]=[(n,w) for n,w in MOOD[k] if 'opened-up' not in n]+[(U+'eye-left-closure',w_),(U+'eye-right-closure',w_)]
BY=-1.55;W0,W1,Z0,Z1=-.98,-.06,1.02,2.02      # back wall, window in it
HAIR=(.27,.25,.235)
HC=(.15,.018,.022)
def tree(x,y,h,m,z=-.6,sn=None):      # a fir with ragged, drooping branches and some snow on them
    r=np.random.default_rng(int(abs(x*977+y*131))+3);n=54;K=13
    for w,mm in((1.,m),(.93,sn)):
        v=[];f=[]
        for i in range(K):
            u=i/K;R=h*.20*(1-u)**.85+.03;z0=z+h*(.10+.86*u);j=R*(1+.34*r.uniform(-1,1,n)*(np.arange(n)%3!=0)-.22*(np.arange(n)%2));k=len(v)
            if mm is sn:z0+=h*.012;j=j*r.uniform(.45,1.,n)
            for q in range(n):a=2*math.pi*q/n;v.append((x+j[q]*w*math.cos(a),y+j[q]*w*math.sin(a),z0-j[q]*.42))
            v.append((x,y,z0+h*.12));f+=[(k+q,k+(q+1)%n,k+n) for q in range(n)]
        me=D.meshes.new('tree');me.from_pydata(v,[],f);me.update();add(me,'tree',mm)
def outside(day,y=None,xr=(-7,5)):      # snow, firs and a hill; blue before sunrise, rose after
    y=y or BY;rr=random.Random(8);sk=quad(30,16,(0,y-15,4),mat('sky',(0,0,0),1,emit=(.12,.23,.50) if not day else (1,.60,.42),es=.75 if not day else 1.25),(math.pi/2,0,math.pi));sk.visible_shadow=False
    sn=mat('snow',(.62,.70,.85),.8,bump=.3,bs=2);box((30,16,.1),(0,y-8.4,-.65+.55),sn,0)
    fm=mat('fir',(.030,.060,.075),.9);fs=mat('firs',(.55,.65,.82),.9)
    for i in range(30):tree(rr.uniform(*xr),y-rr.uniform(6,13),rr.uniform(1.7,3.4),fm,-.2,fs)
    area((0,y-3,6),(math.radians(-25),0,0),8,(.55,.70,1) if not day else (1,.75,.6),420)
    for x,z in((-2.6,1.1),(-2.25,1.1)):quad(.16,.2,(x,y-8,z),mat(f'hw{x}',(0,0,0),1,emit=(1,.62,.25),es=7),(math.pi/2,0,math.pi))
def reception(cam,mood):
    day=mood.startswith('smile');rr=random.Random(5);pan=mat('pan',(.215,.100,.045),.55,bump=.10,bs=7);pan2=mat('pan2',(.16,.072,.032),.55,bump=.10,bs=7);wood=mat('wood',(.30,.145,.062),.33,bump=.10,bs=9);blk=mat('blk',(.013,.013,.015),.35);wh=mat('wh',(.62,.58,.52),.5);br=mat('br',(.68,.42,.14),.25,1)
    # panelled back wall with a window
    for i in range(34):
        x=-2.75+i*.165;m=pan if i%2 else pan2
        if W0-.09<x<W1+.09:box((.160,.05,Z0),(x,BY-.025,Z0/2),m,.004);box((.160,.05,2.8-Z1),(x,BY-.025,(2.8+Z1)/2),m,.004)
        else:box((.160,.05,2.8),(x,BY-.025,1.4),m,.004)
    for q in((W0-.09+-2.9,W0-.09),(W1+.09,2.9)):box((q[1]-q[0],.03,2.8),((q[0]+q[1])/2,BY-.065,1.4),blk,0)
    for q in((0,Z0),(Z1,2.8)):box((W1-W0+.2,.03,q[1]-q[0]),((W0+W1)/2,BY-.065,(q[0]+q[1])/2),blk,0)
    fr=mat('fr',(.42,.37,.30),.5);cx=(W0+W1)/2
    for x in(W0,cx,W1):box((.055 if x!=cx else .035,.08,Z1-Z0+.055),(x,BY,(Z0+Z1)/2),fr,.005)
    for z in(Z0,(Z0+Z1)/2+.08,Z1):box((W1-W0+.05,.08,.055 if z in(Z0,Z1) else .03),(cx,BY,z),fr,.005)
    box((W1-W0+.2,.17,.03),(cx,BY+.05,Z0-.04),fr,.005);sn=mat('sn2',(.75,.80,.9),.8,bump=.4,bs=12)
    for x0 in(W0+.03,cx+.02):
        w=(W1-W0)/2-.05;box((w,.05,.05),(x0+w/2,BY-.05,Z0+.035),sn,.02,(0,.05,0),5)
    outside(day)
    # candle lantern on the sill, a string of small lights round the window
    for i in range(15):
        a=i/14;x=W0-.05+(W1-W0+.1)*a;z=Z1+.075+.02*math.sin(i*2.1)-.05*math.sin(math.pi*((a*3)%1));lathe([(.0095*math.sin(q),-.0125*math.cos(q)) for q in np.linspace(.01,3.13,8)],(x,BY+.045,z),mat(f'fl{i}',(0,0,0),1,emit=(1,.55,.20),es=16),12)
    # shelf with mugs and books, a picture of a mountain, coat hooks with a scarf
    box((1.05,.20,.03),(.72,BY+.10,1.66),wood,.004);x=.24
    for i in range(9):h=rr.uniform(.15,.22);w=rr.uniform(.02,.04);box((w,.13,h),(x+w/2,BY+.09,1.676+h/2),mat(f'bk{i}',rr.choice([(.30,.05,.04),(.05,.13,.14),(.42,.30,.12),(.08,.10,.05),(.45,.40,.32)]),.7),.002);x+=w+.002
    for i in range(4):lathe([(0,0),(.034,0),(.039,.006),(.040,.08),(.036,.08),(.035,.01),(0,.01)],(.70+i*.115,BY+.10,1.676),mat(f'mg{i}',[(.60,.55,.46),(.42,.07,.05),(.12,.24,.25),(.60,.55,.46)][i],.3))
    # four room lamps on a board: one brass plate with four small numbers
    box((.62,.02,.34),(.70,BY+.012,1.33),mat('bd',(.10,.045,.02),.5),.006)
    f=D.fonts.load(os.path.expanduser('~/.fonts/geist-latin-wght-normal.ttf'))
    for i in range(4):
        x=.70+.225-i*.15;box((.075,.006,.05),(x,BY+.025,1.43),br,.002);c=D.curves.new('t','FONT');c.body=str(i+1);c.size=.045;c.align_x='CENTER';c.align_y='CENTER';c.font=f;c.extrude=.0006;add(c,'n',blk,(x,BY+.0292,1.43),(math.pi/2,0,math.pi))
        tube([(x,BY+.025,1.385),(x,BY+.05,1.383),(x,BY+.052,1.392)],.003,br);tube([(x+.012*math.sin(a),BY+.05,1.366-.014*math.cos(a)) for a in np.linspace(0,6.28,20)],.0022,br);box((.007,.003,.062),(x,BY+.05,1.322),br,.0008);box((.020,.003,.010),(x-.009,BY+.05,1.297),br,.0008)
    # the counter
    box((2.3,.62,.045),(0,.42,.745),wood,.010);box((2.2,.05,.72),(0,.68,.36),pan,.006)
    for i in range(13):box((.012,.012,.62),(-1.02+i*.17,.708,.37),pan2,.004)
    # lamp with a paper shade
    lx,ly=.385,.20;lathe([(0,0),(.075,0),(.08,.012),(.05,.03),(.016,.045),(.013,.26),(0,.26)],(lx,ly,.768),br,48);sh=mat('sh',(.80,.55,.30),.8,emit=(1,.52,.20),es=2.3);lathe([(.135,0),(.085,.19)],(lx,ly,1.00),sh,64);lathe([(.0,.0),(.03,.02),(.0,.07)],(lx,ly,1.03),mat('bu',(0,0,0),1,emit=(1,.70,.38),es=20),20)
    # desk bell, guest book and pen, a mug with a spoon
    bx,by=-.36,.50;lathe([(0,0),(.048,0),(.05,.008),(.03,.012)],(bx,by,.768),blk);lathe([(.043,.013),(.041,.026),(.030,.040),(.012,.047),(0,.048)],(bx,by,.768),br,64);lathe([(0,.046),(.005,.047),(.006,.058),(0,.061)],(bx,by,.768),br,20)
    box((.20,.27,.022),(-.42,.24,.779),mat('gb',(.05,.12,.11),.6),.004,(0,0,.15));box((.19,.26,.004),(-.42,.24,.792),wh,.001,(0,0,.15));tube([(-.40,.17,.798),(-.33,.29,.80)],.004,blk)
    mx,my=.20,.47;mug=mat('mug',(.60,.55,.46),.3);lathe([(0,0),(.034,0),(.040,.006),(.041,.085),(.038,.087),(.036,.082),(.035,.012),(0,.01)],(mx,my,.768),mug);lathe([(0,0),(.0355,0)],(mx,my,.843),mat('cof',(.05,.02,.01),.08));tube([(mx+.041+.027*math.sin(a),my,.811+.027*math.cos(a)) for a in np.linspace(.25,math.pi-.25,16)],.0052,mug)
    # chair back, side wall
    box((.46,.045,.46),(0,-.66,.78),wood,.02,(-.08,0,0),6);box((5.6,6,.05),(0,.5,2.8),pan2,0);box((5.6,6,.05),(0,.5,-.03),pan2,0)
    # phone and keeper
    e=Matrix((XR,UP,N)).transposed().to_euler();box((.0762,.158,.0085),C,blk,.0038,e,5);p=quad(.0708,.1528,C+N*.0047,mat('pscr',(.004,.004,.005),.10),e);p.name='phone_screen';p.pass_index=7
    look_=tuple(C+Vector((-.02,0,.17 if cam=='face' else .10 if cam=='wide' else 0)))
    if day:look_=(-.30,1.5,1.24)
    person(look=look_,lean=3,grip=(C,UP,N),beard=True,beardlen=.030,phones_=False,cache='inn',hair=HAIR,skin=(.54,.31,.225),hood=HC,specs=mat('sp',(.05,.035,.02),.3,.6),targets=SHAPE+MOOD[mood])
    # light: lamp from his left, blue snow light behind
    world((.05,.075,.14) if not day else (.34,.26,.24),.6 if cam=='wide' or not day else .35);k={'wide':1,'face':.55,'phone':.5}[cam]
    l=D.lights.new('lp','POINT');l.energy=(16 if cam!='face' else 9)*(1 if not day else .8);l.color=(1,.60,.28);l.shadow_soft_size=.07;o=D.objects.new('lp',l);bpy.context.collection.objects.link(o);o.location=(lx,ly,1.08)
    area((cx,BY+.10,1.55),(math.radians(90),0,math.pi),.9,(.38,.58,1) if not day else (1,.62,.42),8 if not day else 16,.95)
    area((-1.5,1.5,1.9),(math.radians(-55),0,math.radians(-45)),1.0,(.50,.66,1) if not day else (1,.80,.66),(26 if not day else 36 if cam=='wide' else 30)*k)
    area((.4,.2,2.7),(0,0,0),1.4,(1,.66,.38),16*k)
    area(C+N*.012,e,.065,(.82,.88,1),{'wide':1.0,'face':.9,'phone':.08}[cam],.14)
    if cam=='face':area((-.02,.62,1.28),(math.radians(-90),0,0),.10,(1,.95,.9),.45)
    if cam=='phone':area((.5,-.6,1.7),(math.radians(20),math.radians(20),0),.5,(1,.62,.32),6)
LED=[]
def hall(state):      # four doors with number locks, a window at the end, snow light on the boards
    pan=mat('pan',(.20,.17,.15),.7,bump=.10,bs=7);wn=mat('wn',(.13,.055,.025),.5,bump=.1,bs=7);dr=mat('dr',(.050,.105,.105),.42,bump=.05,bs=9);fr=mat('fr',(.30,.26,.21),.5);br=mat('br',(.60,.38,.14),.28,1);blk=mat('blk',(.012,.012,.014),.3);st=mat('st',(.30,.31,.33),.35,.9);X=.98;L=7.0
    box((2*X,L+1,.05),(0,L/2-.3,-.025),mat('fl',(.13,.058,.028),.22,bump=.12,bs=5),0)
    for i in range(9):box((.004,L+1,.002),(-X+.18*(i+.5),L/2-.3,.0005),blk,0)
    box((.62,L-1.1,.012),(0,L/2-.35,.006),mat('rug',(.20,.020,.018),.95,sheen=.4),.004);[box((.02,L-1.1,.0125),(s*.26,L/2-.35,.0065),mat(f'rg{s}',(.50,.34,.14),.95),0) for s in(-1,1)]
    box((2*X+.2,L+1,.05),(0,L/2-.3,2.42),mat('ce',(.22,.19,.17),.9),0)
    for s in(-1,1):
        box((.06,L+1,2.5),(s*(X+.03),L/2-.3,1.2),pan,0);box((.03,L+1,.95),(s*(X-.012),L/2-.3,.475),wn,.004);box((.05,L+1,.035),(s*(X-.02),L/2-.3,.965),wn,.006);box((.05,L+1,.06),(s*(X-.02),L/2-.3,2.37),wn,.006)
    f=D.fonts.load(os.path.expanduser('~/.fonts/geist-latin-wght-normal.ttf'));n=0
    for y,s in((3.3,-1),(3.9,1),(4.78,-1),(5.4,1)):
        n+=1;x=s*(X-.03);box((.07,.98,2.12),(x,y,1.05),fr,.008);box((.05,.84,2.02),(x-s*.018,y,1.01),dr,.006)
        for z,h in((1.48,.74),(.55,.62)):box((.012,.56,h),(x-s*.044,y,z),mat(f'dp{n}{z}',(.040,.085,.085),.42),.010)
        yk=y-.33;box((.050,.080,.18),(x-s*.054,yk,1.10),blk,.008,(0,0,0),4)
        for a in range(3):
            for b in range(4):box((.006,.014,.018),(x-s*.080,yk-.021+a*.021,1.045+b*.026),st,.002)
        led=lathe([(.0075*math.sin(q),-.0075*math.cos(q)) for q in np.linspace(.01,3.13,10)],(x-s*.070,yk-.044,1.150),mat(f'led{n}',(.02,.02,.02),.3),16);led.name=f'LED{n}'
        tube([(x-s*.05,yk,.97),(x-s*.095,yk,.97),(x-s*.10,yk+.02,.97),(x-s*.10,yk+.11,.97)],.0085,br)
        box((.008,.11,.11),(x-s*.045,y,1.70),br,.004);c=D.curves.new('t','FONT');c.body=str(n);c.size=.10;c.align_x='CENTER';c.align_y='CENTER';c.font=f;c.extrude=.001;add(c,'n',blk,(x-s*.0505,y,1.70),(math.pi/2,0,-s*math.pi/2))
        # shoes by the door
        if n in(1,2,4):
            for k in(0,1):
                m=mat(f'bo{n}',[(.24,.11,.04),(.24,.11,.04),(.05,.06,.07),(.35,.05,.04)][n-1],.5,bump=.1,bs=60) if k==0 else D.materials[f'bo{n}'];y0=y+.62+k*.12;x0=s*(X-.17);box((.24,.085,.05),(x0,y0,.040),m,.022,(0,0,s*.06*(k-.5)),5);box((.11,.085,.19),(x0+s*.055,y0,.115),m,.025,(0,0,0),5);box((.26,.092,.018),(x0,y0,.010),blk,.006)
    # end wall with a tall window
    Ye=L;wa,wb,za,zb=-.42,.42,.42,2.06
    for bx_ in(((X+wa)/1,(-X+wa)/2,0,2.45),((X-wb),(X+wb)/2,0,2.45)):box((bx_[0],.1,2.5),(bx_[1],Ye+.05,1.2),pan,0)
    box((wb-wa,.1,za),(0,Ye+.05,za/2),pan,0);box((wb-wa,.1,2.5-zb),(0,Ye+.05,(2.5+zb)/2),pan,0)
    for x in(wa,0,wb):box((.05 if x else .03,.08,zb-za),(x,Ye,(za+zb)/2),fr,.005)
    for z in(za,1.0,1.55,zb):box((wb-wa+.05,.08,.05 if z in(za,zb) else .03),(0,Ye,z),fr,.005)
    q=quad(14,9,(0,Ye+11,3),mat('sky',(0,0,0),1,emit=(.16,.30,.62),es=1.15),(math.pi/2,0,0));q.visible_shadow=False;box((14,11,.1),(0,Ye+5.6,-.1),mat('snow',(.62,.70,.85),.8,bump=.3,bs=2),0);fm=mat('fir',(.028,.055,.075),.9);fs=mat('firs',(.55,.65,.82),.9);rr=random.Random(4);area((0,Ye+3,6),(math.radians(25),0,0),8,(.55,.70,1),420)
    for i in range(12):tree(rr.uniform(-3,3),Ye+rr.uniform(5,9.5),rr.uniform(1.5,2.8),fm,-.1,fs)
    # two weak wall lamps
    for y,s in((2.45,-1),):
        lathe([(.055,0),(.035,.12)],(s*(X-.10),y,1.78),mat(f'sh{s}',(.8,.55,.3),.8,emit=(1,.50,.18),es=2.2),40);tube([(s*(X-.02),y,1.76),(s*(X-.10),y,1.76),(s*(X-.10),y,1.80)],.007,br);l=D.lights.new('lp','POINT');l.energy=5.;l.color=(1,.56,.24);l.shadow_soft_size=.05;o=D.objects.new('lp',l);bpy.context.collection.objects.link(o);o.location=(s*(X-.16),y,1.80)
    world((.04,.06,.12),.45);area((0,Ye-.12,1.25),(math.radians(-90),0,0),.8,(.36,.56,1),60,1.6);area((0,-.6,2.0),(math.radians(62),0,0),.8,(.45,.60,1),7);area((0,1.4,2.3),(0,0,0),.6,(1,.62,.34),2.5)
    if state=='man':
        a=set(D.objects);person(look=(0,1.4,1.10),lean=2,grip=(C,UP,N),beard=True,beardlen=.030,phones_=False,cache='inn_s',hair=HAIR,skin=(.54,.31,.225),hood=HC,targets=SHAPE+MOOD['cold'],stand=2)
        M=Matrix.Translation((-.04,6.1,.36))@Matrix.Rotation(math.pi,4,'Z')      # he walks towards us from the window
        e=Matrix((XR,UP,N)).transposed().to_euler();box((.0762,.158,.0085),C,blk,.0038,e,5);quad(.0708,.1528,C+N*.0047,mat('pscr',(0,0,0),.2,emit=(.75,.86,1),es=2.2),e)
        for sx in(-1,1):box((.098,.27,.085),(sx*.105,-.33,-.315),mat(f'sh_{sx}',(.03,.022,.018),.5),.035,(0,0,-sx*.1),5)
        bpy.context.view_layer.update()
        for o in set(D.objects)-a:o.matrix_world=M@o.matrix_world
CAM={'wide':((-.10,2.22,1.33),(-.045,-.25,1.135),45,2.8),'face':((-.27,.50,1.075),(.010,-.20,1.150),58,2.8),'phone':(tuple(C+N*.37+UP*.012),tuple(C-UP*.022),50,3.2),'hall':((.03,-.60,1.28),(-.0,4.,1.14),35,4.)}
if __name__=='__main__':
    import time;t=time.time();name,cam,state,w,h,spp=sys.argv[1:7];w,h=int(w),int(h)
    reset(w,h,int(spp));hall(state) if cam=='hall' else reception(cam,state);l,a,le,f=CAM[cam];s=bpy.context.scene;bpy.context.view_layer.update();o=D.objects.get('phone_screen');L=Vector(l)
    if cam=='hall':fd=4.2
    elif cam=='phone':fd=(C-L).length
    else:e=max((s['eye_l'],s['eye_r']),key=lambda q:-(Vector(q)-L).length);fd=(Vector(e)-L).length*(.985 if cam=='face' else 1)
    look(l,a,le,f,fd);bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wc
    if o:json.dump([[wc(s,s.camera,o.matrix_world@v.co).x*1152,(1-wc(s,s.camera,o.matrix_world@v.co).y)*2048] for v in o.data.vertices],open(f'{name}.quad.json','w'))
    if cam=='hall':json.dump([[wc(s,s.camera,D.objects[f'LED{i}'].matrix_world.translation).x*1152,(1-wc(s,s.camera,D.objects[f'LED{i}'].matrix_world.translation).y)*2048,(D.objects[f'LED{i}'].matrix_world.translation-L).length] for i in(1,2,3,4)],open(f'{name}.led.json','w'))
    print('built',round(time.time()-t))
    if len(sys.argv)>7:r=s.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x,r.border_min_y,r.border_max_x,r.border_max_y=[float(x) for x in sys.argv[7].split(',')];render(f'/home/claude/movie/{name}.png');sys.exit()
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
