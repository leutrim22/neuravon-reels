# Film 06 set: a sunny kitchen, a mother in a yellow sweater, a tablet on a low stand.
# python3 ep06_set.py <plate> <cam: tap|wide|face|top> <mood calm|sad|smile[_blink|_blinkhalf]> <w> <h> <samples> [finger lift in degrees]
from setb import *
import setb,json,os,sys
from human import person,fabric
U='expression/units/caucasian/'
SHAPE=[('macrodetails/caucasian-female-old',.42),('macrodetails/caucasian-female-young',-.42),('head/head-oval',.35),('head/head-round',.25),('neck/neck-scale-horiz-decr',.3),('mouth/mouth-lowerlip-volume-incr',.3),('mouth/mouth-upperlip-volume-incr',.25),('torso/torso-scale-horiz-decr',.3)]+[(f'armslegs/{s}-{p}arm-scale-{a}-decr',.45) for s in 'lr' for p in('upper','lower') for a in('horiz','depth')]+[(f'eyes/{s}-eye-scale-incr',.16) for s in 'lr']
MOOD={'calm':[(U+'mouth-corner-puller',.32),(U+'eye-left-opened-up',.3),(U+'eye-right-opened-up',.3)],
 'smile':[(U+'mouth-corner-puller',.70),(U+'eye-left-opened-up',.30),(U+'eye-right-opened-up',.30),(U+'eyebrows-left-up',.18),(U+'eyebrows-right-up',.18)],
 'sad':[(U+'eyebrows-left-inner-up',.85),(U+'eyebrows-right-inner-up',.85),(U+'eye-left-opened-up',.5),(U+'eye-right-opened-up',.5),(U+'mouth-depression',.22),(U+'mouth-open',.05)]}
for k in list(MOOD):
    for q,w_ in(('_blink',1),('_blinkhalf',.52)):MOOD[k+q]=[(n,w) for n,w in MOOD[k] if 'opened-up' not in n]+[(U+'eye-left-closure',w_),(U+'eye-right-closure',w_)]
WX=-1.75;WY0,WY1,WZ0,WZ1=-1.35,1.35,.98,2.35;BY=-1.95;DESK=.753
SUN=Vector((1.0,-.30,-.62)).normalized()
TW,TH=.165,.236;TL=math.radians(20);T=Vector((.015,.215,DESK+.062));TR=Matrix.Rotation(TL,3,'X')      # tablet: centre and tilt, top edge up
BTN=(.012,.004)                                                                                   # the button, on the glass
def on(x,y,z=0):return T+TR@Vector((x,y,z))
def pic(name,f,crop=None):
    m=mat(name,(.5,.5,.5),.35);nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=D.images.load(f,check_existing=True);nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);return m
def kitchen(cam,mood,lift):
    rr=random.Random(6);wall=mat('wall',(.62,.55,.42),.9,bump=.12,bs=24);cab=mat('cab',(.20,.33,.36),.45);wood=mat('wood',(.46,.27,.13),.40,bump=.10,bs=9);blk=mat('blk',(.014,.014,.016),.35);white=mat('white',(.74,.72,.67),.35);fr=mat('fr',(.72,.70,.66),.45);br=mat('br',(.60,.40,.16),.3,1);top=mat('top',(.60,.57,.52),.3)
    box((7,7,.05),(0,0,-.03),mat('fl',(.40,.27,.16),.45,bump=.1,bs=6),0);box((5,.1,3),(.6,BY-.05,1.5),wall,0);box((5,.1,3),(.6,2.9,1.5),wall,0);box((.1,6,3),(2.1,0,1.5),wall,0);box((5,6,.05),(.6,0,2.75),mat('ce',(.7,.69,.66),.9),0)
    Y0,Y1=-2.2,3.;box((.12,Y1-Y0,WZ0),(WX-.06,(Y0+Y1)/2,WZ0/2),wall,0);box((.12,Y1-Y0,2.9-WZ1),(WX-.06,(Y0+Y1)/2,(2.9+WZ1)/2),wall,0);box((.12,WY0-Y0,3),(WX-.06,(Y0+WY0)/2,1.5),wall,0);box((.12,Y1-WY1,3),(WX-.06,(Y1+WY1)/2,1.5),wall,0)
    for y in(WY0,WY0+.9,WY0+1.8,WY1):box((.07,.05,WZ1-WZ0),(WX-.05,y,(WZ0+WZ1)/2),fr,.004)
    for z in(WZ0,1.85,WZ1):box((.08,WY1-WY0+.05,.045),(WX-.04,(WY0+WY1)/2,z),fr,.004)
    box((.24,WY1-WY0+.1,.03),(WX+.08,(WY0+WY1)/2,WZ0-.03),white,.005)
    for y0 in(WY0-.05,WY1+.05):      # curtains
        pts=[];n=60;v=[];f=[]
        for i in range(n+1):y=y0+(-.17+.34*i/n);x=WX+.13+.022*math.sin(i*.75);v+=[(x,y,.75),(x*1.0,y0+(y-y0)*.8,2.5)]
        f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)];me=D.meshes.new('cu');me.from_pydata(v,[],f);me.update();me.polygons.foreach_set('use_smooth',[True]*n);add(me,'cu',mat('cu%f'%y0,(.75,.70,.60),.9))
    # garden light outside
    o=quad(16,10,(WX-7,0,2.5),mat('sky',(0,0,0),1,emit=(.72,.86,1),es=1.7),(math.pi/2,0,math.pi/2));o.visible_shadow=False
    for i in range(16):o=lathe([(.55*math.sin(a),-.55*math.cos(a)) for a in np.linspace(.01,3.13,10)],(WX-4.6+rr.uniform(-.6,.6),-4+i*.55,rr.uniform(.6,1.5)),mat(f'bush{i}',(.10+.05*rr.random(),.24+.08*rr.random(),.06),.9),14);o.visible_shadow=False
    # back wall: tiles, lower cupboards, shelf with plates and jars, framed family photos
    tile=mat('tile',(.72,.70,.63),.18)
    for i in range(22):
        for j in range(5):box((.148,.012,.098),(-1.6+i*.152,BY+.006,.98+j*.102),tile,.003)
    box((3.6,.60,.04),(.25,BY+.30,.90),top,.004)
    for i in range(6):
        x=-1.35+i*.60;box((.585,.56,.80),(x,BY+.29,.46),cab,.004);box((.12,.02,.012),(x,BY+.585,.76),br,.004)
    box((1.5,.24,.032),(-.85,BY+.13,1.72),wood,.004);box((1.2,.24,.032),(1.15,BY+.13,1.72),wood,.004)
    for i in range(6):lathe([(0,0),(.05,.005),(.105,.02),(.107,.024),(.05,.01),(0,.008)],(-1.38+i*.028,BY+.10,1.86),mat('pl%d'%i,rr.choice([(.72,.70,.65),(.30,.45,.50),(.70,.45,.25)]),.25),40,(0,math.pi/2-.14,0))
    for i in range(5):
        h=.13+.04*rr.random();lathe([(0,0),(.046,0),(.05,.01),(.05,h),(.043,h+.012),(0,h+.012)],(-1.0+i*.125,BY+.13,1.736),mat('jar%d'%i,rr.choice([(.62,.36,.12),(.55,.20,.08),(.68,.62,.48),(.24,.30,.14)]),.22),32);lathe([(0,0),(.047,0),(.047,.02),(0,.022)],(-1.0+i*.125,BY+.13,1.736+h+.012),wood,32)
    lf=mat('leaf',(.09,.22,.06),.5);px,py=.80,BY+.14;lathe([(0,0),(.05,0),(.062,.10),(.055,.10),(.045,.02),(0,.02)],(px,py,1.736),mat('pot',(.55,.25,.13),.6))
    for i in range(26):a=i*2.4;L=.10+.13*rr.random();e=(px+L*math.cos(a),py+.03+.35*abs(L*math.sin(a)),1.83+L*(.9-1.5*(i%3==0)));tube([(px,py,1.83),(px+.5*L*math.cos(a),py+.02,1.83+L*.7),e],.0022,lf);lathe([(0,-.03),(.017,-.006),(.015,.01),(0,.034)],e,lf,10,(rr.random()*2,rr.random()*2,0))
    lathe([(0,0),(.09,0),(.10,.02),(.10,.15),(.06,.19),(0,.20)],(-.92,BY+.32,.92),mat('ket',(.62,.10,.07),.22),48);tube([(-.92+.10*math.cos(a),BY+.32,1.11+.08*math.sin(a)) for a in np.linspace(.1,3.04,20)],.007,blk)
    for x,z,w,h,f_ in((1.05,2.12,.27,.36,'ph_a.png'),(1.42,2.10,.25,.32,'ph_b.png'),(-.30,1.44,.23,.28,'ph_c.png')):
        box((w+.03,.02,h+.03),(x,BY+.012,z),wood if x>0 else white,.003);quad(w,h,(x,BY+.0235,z),pic(f_,f'/home/claude/movie/{f_}'),(math.pi/2,0,math.pi))
    # table
    box((1.75,.92,.036),(.05,.46,.735),wood,.008);[box((.06,.06,.72),(.05+sx*.78,.46+sy*.38,.36),wood,.004) for sx in(-1,1) for sy in(-1,1)]
    cl=mat('cloth',(.70,.67,.60),.9,bump=.15,bs=300);box((.62,.42,.003),(.02,.24,DESK+.0015),cl,.001,(0,0,.03))
    mug=mat('mug',(.66,.23,.10),.3);mx,my=-.235,.30;lathe([(0,0),(.034,0),(.040,.006),(.041,.085),(.038,.087),(.036,.082),(.035,.012),(0,.01)],(mx,my,DESK+.003),mug);lathe([(0,0),(.0355,0)],(mx,my,DESK+.072),mat('cof',(.06,.025,.01),.08));tube([(mx-.041-.027*math.sin(a),my,.799+.027*math.cos(a)) for a in np.linspace(.25,math.pi-.25,16)],.0052,mug)
    if cam!='tap':
        vx,vy=-.43,.50;gl=mat('gl',(.75,.85,.88),.03,trans=1);lathe([(0,0),(.045,0),(.055,.03),(.05,.12),(.036,.17),(.042,.20),(.039,.20),(.033,.17),(.047,.12),(.052,.03),(.04,.006),(0,.006)],(vx,vy,DESK),white)
        for i in range(9):
            a=i*2.4;q=.03+.012*i;e=Vector((vx+q*math.cos(a)*1.2,vy+q*math.sin(a),DESK+.36+.05*rr.random()));tube([(vx,vy,DESK+.05),(vx+.3*q*math.cos(a),vy+.3*q*math.sin(a),DESK+.22),tuple(e)],.0028,lf);lathe([(.004,-.035),(.020,-.026),(.026,-.004),(.021,.018),(.010,.030),(.004,.026)],tuple(e),mat('tu%d'%i,rr.choice([(.72,.09,.05),(.78,.36,.05),(.72,.18,.22)]),.5),18,(rr.uniform(-.3,.3),rr.uniform(-.3,.3),0))
    bx,by=.44,.50;lathe([(0,0),(.05,0),(.06,.008),(.125,.062),(.120,.064),(.055,.014),(0,.012)],(bx,by,DESK),mat('bowl',(.18,.32,.36),.3))
    for i,(a,b,c) in enumerate(((-.045,0,.048),(.045,.02,.048),(0,-.045,.05),(.005,.05,.048),(.0,.0,.098))):lathe([(.040*math.sin(q),-.038*math.cos(q)) for q in np.linspace(.01,3.13,18)],(bx+a,by+b,DESK+c),mat('or%d'%i,(.80,.30,.03),.45,bump=.1,bs=400),28)
    # tablet
    e=TR.to_euler();al=mat('al',(.50,.51,.53),.3,.9);box((TW+.017,TH+.017,.0062),T,al,.003,e,5);box((TW+.0145,TH+.0145,.0012),on(0,0,.0032),blk,.0004,e);q=quad(TW,TH,on(0,0,.0042),mat('pscr',(.004,.004,.005),.10),e);q.name='phone_screen';q.pass_index=7
    box((.13,.07,.055),T+Vector((0,.05,-.028)),wood,.006)
    # chair
    y=-.40;box((.44,.04,.40),(0,y-.25,.74),wood,.02,(-.1,0,0),6);box((.46,.44,.05),(0,y+.02,.45),wood,.02,(0,0,0),5);[tube([(sx*.19,y+.02+sy*.18,.44),(sx*.21,y+.02+sy*.20,0)],.016,wood) for sx in(-1,1) for sy in(-1,1)]
    tgt={'wide':(.02,.20,.92),'tap':tuple(T),'top':tuple(T),'face':(.10,.42,1.03)}[cam]
    if cam=='face' and mood.startswith('sad'):tgt=(.16,.50,1.08)
    if cam=='face' and mood.startswith('smile'):tgt=(.12,.75,1.17)
    if cam=='wide' and mood.startswith('smile'):tgt=(.05,.6,1.0)
    if mood!='none':person(look=tgt,lean=6,hands=((-.17,.06,.800),(.10,.045,.86)),point=(tuple(on(*BTN,.011)),lift),female=True,updo=True,beard=False,phones_=False,hooded=False,cache='mum',hair=(.40,.37,.34),skin=(.56,.335,.25),lips=(.46,.16,.14),hood=(.62,.36,.055),gold=mat('gold',(.8,.5,.18),.25,1),specs=mat('sp',(.16,.06,.03),.3),targets=SHAPE+MOOD.get(mood,[]))
    # ---- light: morning sun through the window, a bright soft room
    world((.62,.72,.88),{'tap':.32,'wide':.42,'face':.30,'top':.32}[cam]);l=D.lights.new('s','SUN');l.energy={'tap':3.2,'wide':4.2,'face':2.3,'top':3.2}[cam];l.color=(1,.80,.55);l.angle=.012;o=D.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=SUN.to_track_quat('-Z','Y').to_euler()
    area((WX+.25,0,1.65),(0,math.radians(-90),0),1.3,(.85,.93,1),16 if cam!='face' else 9,2.4);area((.3,.4,2.68),(0,0,0),2.0,(1,.93,.82),16 if cam=='wide' else 9)
    if cam=='face':area((.75,1.0,1.55),(math.radians(-70),0,math.radians(145)-math.pi),.5,(1,.92,.84),2.2)
    if cam=='wide':area((.9,2.2,2.2),(math.radians(-60),0,math.radians(160)-math.pi),1.2,(1,.94,.86),14)
CAM={'tap':((-.035,-.095,1.215),(.022,.190,.785),41,3.6),'wide':((.55,1.86,1.42),(-.035,-.30,1.00),42,3.0),'face':((.36,.60,1.15),(.012,-.17,1.165),60,2.8),'top':((.045,-.10,1.235),(.016,.192,.792),46,4)}
if __name__=='__main__':
    import time;t=time.time();name,cam,mood,w,h,spp=sys.argv[1:7];lift=float(sys.argv[7]) if len(sys.argv)>7 else 0.;w,h=int(w),int(h)
    reset(w,h,int(spp));kitchen(cam,mood,lift);l,a,le,f=CAM[cam];s=bpy.context.scene;bpy.context.view_layer.update();o=D.objects.get('phone_screen')
    if cam in('wide','face'):e=max((s['eye_l'],s['eye_r']),key=lambda q:-(Vector(q)-Vector(l)).length);fd=(Vector(e)-Vector(l)).length*(.985 if cam=='face' else 1)
    else:fd=(on(*BTN)-Vector(l)).length
    look(l,a,le,f,fd);bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wc
    P=lambda ob:[[wc(s,s.camera,ob.matrix_world@v.co).x*1152,(1-wc(s,s.camera,ob.matrix_world@v.co).y)*2048] for v in ob.data.vertices]
    json.dump(P(o),open(f'{name}.quad.json','w'));print('built',round(time.time()-t))
    r=s.render;bd=None
    if 'blink' in mood:
        e=[wc(s,s.camera,Vector(s[k])) for k in('eye_l','eye_r')];bd=(min(q.x for q in e)-.09,min(q.y for q in e)-.035,max(q.x for q in e)+.09,max(q.y for q in e)+.045)
    if len(sys.argv)>8:bd=[float(x) for x in sys.argv[8].split(',')]      # x0,y0,x1,y1 from the bottom left: only this part is rendered
    if bd:r.use_border=True;r.use_crop_to_border=False;r.border_min_x=max(0,bd[0]);r.border_min_y=max(0,bd[1]);r.border_max_x=min(1,bd[2]);r.border_max_y=min(1,bd[3]);json.dump([r.border_min_x,1-r.border_max_y,r.border_max_x,1-r.border_min_y],open(f'{name}.box.json','w'))
    render(f'/home/claude/movie/{name}.png');print(name,'done',round(time.time()-t),'s')
    if w>1000 and 'blink' not in mood:
        r.use_border=False;s.cycles.use_denoising=False;s.cycles.samples=1;s.cycles.max_bounces=0;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;s.camera.data.dof.use_dof=False;im=s.render.image_settings
        try:im.media_type='MULTI_LAYER_IMAGE'
        except Exception as e:print(e)
        im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True);import OpenEXR;ch={}
        for p in OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True).parts:ch.update(p.channels)
        g=lambda f:np.array(ch[[c for c in ch if f(c)][0]].pixels,np.float32);z=g(lambda c:'epth' in c or c.endswith('.Z') or c.endswith('.V'));np.save(f'zz_{name}.npy',z);i=[c for c in ch if 'ndex' in c];np.save(f'mm_{name}.npy',(np.array(ch[i[0]].pixels,np.float32)==7).astype(np.uint8)) if i else None
