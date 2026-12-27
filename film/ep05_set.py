# Film 05 set: a small office at dusk, orange street light through blinds, a wall clock, a freelancer in a cream sweater.
# python3 ep05_set.py <plate> <cam: wide|clock|phone|face|side> <mood calm|cold|smile[_blink|_blinkhalf]> <w> <h> <samples>
from setb import *
import setb,json,os,sys
from human import person,fabric
U='expression/units/caucasian/'
SHAPE=[(f'eyes/{s}-eye-{k}-incr',.55) for s in 'lr' for k in ('height1','height2','height3')]+[(f'eyes/{s}-eye-scale-incr',.15) for s in 'lr']+[('macrodetails/asian-male-young',.80),('macrodetails/caucasian-male-young',-.80),('chin/chin-width-decr',.2)]
MOOD={'calm':[(U+'eye-left-opened-up',.5),(U+'eye-right-opened-up',.5)],
 'cold':[(U+'eyebrows-left-inner-up',.5),(U+'eyebrows-right-inner-up',.5),(U+'eye-left-opened-up',.75),(U+'eye-right-opened-up',.75),(U+'mouth-open',.03)],
 'smile':[(U+'mouth-corner-puller',.55),(U+'eyebrows-left-inner-up',.25),(U+'eyebrows-right-inner-up',.25),(U+'eye-left-opened-up',.5),(U+'eye-right-opened-up',.5),(U+'eyebrows-left-up',.12),(U+'eyebrows-right-up',.12)]}
for k in list(MOOD):
    for q,w_ in(('_blink',1),('_blinkhalf',.52)):MOOD[k+q]=[(n,w) for n,w in MOOD[k] if 'opened-up' not in n]+[(U+'eye-left-closure',w_),(U+'eye-right-closure',w_)]
WX=-1.75;WY0,WY1,WZ0,WZ1=-1.75,1.9,.95,2.55        # the window with blinds, in the left wall
BY=-1.95                                             # back wall
CK=Vector((.03,BY+.045,1.875));CR=.205                # wall clock: centre of the dial, radius
SUN=Vector((1.0,-.52,-.27)).normalized()             # orange light travels this way
DESK=.753
def text(txt,loc,h,m,rot):
    c=D.curves.new('t','FONT');c.body=txt;c.size=h;c.align_x='CENTER';c.align_y='CENTER';c.font=D.fonts.load(os.path.expanduser('~/.fonts/geist-latin-wght-normal.ttf'));c.offset=.0006;return add(c,'text',m,loc,rot)
def laptop(ly=.155):
    al=mat('al',(.30,.31,.33),.34,.9);blk=D.materials['blk'];box((.325,.225,.013),(0,ly,.7605),al,.0055,(0,0,0),5);kb=mat('key',(.02,.02,.022),.5);box((.285,.105,.0015),(0,ly+.035,.7672),mat('well',(.05,.05,.053),.6),0)
    for r in range(5):
        for c in range(14):box((.0165,.0165,.0022),(-.130+c*.02,ly-.006+r*.0202,.7685),kb,.0008)
    box((.105,.066,.0008),(0,ly-.066,.7672),mat('pad',(.26,.27,.29),.3,.8),.0003);tl=math.radians(17);R=Matrix.Rotation(-tl,3,'X');h=Vector((0,ly+.112,.769));c=h+R@Vector((0,0,.108));box((.325,.006,.215),c,al,.0025,(-tl,0,0),4);box((.318,.0012,.208),c+R@Vector((0,-.0032,0)),blk,0,(-tl,0,0))
    return quad(.304,.190,c+R@Vector((0,-.0042,.002)),mat('ls',(.004,.004,.005),.22),(math.pi/2-tl,0,0))
def office(cam,mood):
    wall=mat('wall',(.17,.20,.215),.92,bump=.18,bs=24);wood=mat('wood',(.20,.105,.052),.38,bump=.12,bs=9);blk=mat('blk',(.014,.014,.016),.4);sl=mat('sl',(.42,.36,.28),.5);fr=mat('fr',(.035,.036,.04),.45);br=mat('br',(.55,.36,.14),.3,1)
    box((7,7,.05),(0,0,-.03),mat('fl',(.07,.05,.038),.45,bump=.1,bs=6),0);box((5,.1,3),(.6,BY-.05,1.5),wall,0);box((5,.1,3),(.6,2.35,1.5),wall,0);box((.1,6,3),(2.1,0,1.5),wall,0);box((5,6,.05),(.6,0,2.85),mat('ce',(.2,.21,.22),.9),0)
    # window wall with an opening
    Y0,Y1=-2.2,2.5;box((.12,Y1-Y0,WZ0),(WX-.06,(Y0+Y1)/2,WZ0/2),wall,0);box((.12,Y1-Y0,2.9-WZ1),(WX-.06,(Y0+Y1)/2,(2.9+WZ1)/2),wall,0);box((.12,WY0-Y0,3),(WX-.06,(Y0+WY0)/2,1.5),wall,0);box((.12,Y1-WY1,3),(WX-.06,(Y1+WY1)/2,1.5),wall,0)
    for y in(WY0,(WY0+WY1)/2,WY1):box((.07,.05,WZ1-WZ0),(WX-.05,y,(WZ0+WZ1)/2),fr,.004)
    for z in(WZ0,WZ1):box((.09,WY1-WY0+.05,.05),(WX-.04,(WY0+WY1)/2,z),fr,.004)
    box((.16,WY1-WY0+.1,.03),(WX+.03,(WY0+WY1)/2,WZ0-.03),mat('sill',(.4,.39,.37),.5),.005)
    n=int((WZ1-WZ0)/.052)
    for i in range(n):box((.050,WY1-WY0-.03,.0025),(WX+.045,(WY0+WY1)/2,WZ0+(.04 if cam!='phone' else .018)+i*.052),sl,0,(0,math.radians(-13),0))
    for y in(WY0+.35,(WY0+WY1)/2,WY1-.35):tube([(WX+.072,y,WZ0+.02),(WX+.072,y,WZ1)],.0016,sl)
    box((.055,WY1-WY0,.05),(WX+.045,(WY0+WY1)/2,WZ1-.02),sl,.006)
    # dusk outside
    quad(14,9,(WX-7,-1,2.5),mat('sky',(0,0,0),1,emit=(.95,.42,.20),es=.75),(math.pi/2,0,math.pi/2));bd=mat('bld',(.03,.028,.04),.9);rr=random.Random(5)
    for i in range(12):
        h=rr.uniform(2,4.4);y=-6+i*.95;box((.6,.9,h),(WX-5.6,y,h/2-1),bd,0)
        for a in range(2):
            for b in range(4):
                if rr.random()<.4:quad(.22,.3,(WX-5.28,y-.2+a*.4,h-1.4-b*.55),mat(f'w{i}{a}{b}',(0,0,0),1,emit=(1,.62,.28),es=2.5),(math.pi/2,0,math.pi/2))
    for o_ in D.objects:
        if o_.location.x<WX-3:o_.visible_shadow=False       # the street light comes from beyond the painted sky
    # wall clock: hands are drawn live on it by ep05.py
    ry=(-math.pi/2,0,0);lathe([(0,-.044),(CR+.012,-.044),(CR+.020,-.036),(CR+.020,.006),(CR+.014,.014),(CR+.004,.012),(CR,.0)],tuple(CK),mat('rim',(.018,.018,.02),.28),96,ry);lathe([(0,0),(CR+.004,0)],tuple(CK),mat('dial',(.66,.64,.58),.55),96,ry)
    ink=mat('ink',(.012,.012,.014),.6)
    for i in range(60):
        a=math.radians(i*6);L,w=(.024,.0062) if i%5==0 else (.010,.0022);q=CR-.012-L/2;box((w,.0012,L),(CK.x+q*math.sin(a),CK.y+.001,CK.z+q*math.cos(a)),ink,0,(0,a,0))
    # she sees it as we do: numbers read from the room
    for i in range(1,13):a=math.radians(i*30);text(str(i),(CK.x-.0+(CR-.060)*math.sin(-a),CK.y+.0015,CK.z+(CR-.060)*math.cos(a)),.040,ink,(math.pi/2,0,math.pi))
    q=quad(2*CR,2*CR,CK+Vector((0,.003,0)),None,(math.pi/2,0,math.pi));q.hide_render=True;q.name='clock_face'
    # shelf, folders, plant, framed prints on the back wall
    box((1.0,.24,.028),(-1.05,BY+.13,1.30),wood,.004);box((.95,.24,.028),(1.15,BY+.13,1.30),wood,.004)
    for i in range(13):h=.24+.03*rr.random();box((.045+.012*rr.random(),.19,h),(-1.47+i*.066,BY+.12,1.314+h/2),mat('fo%d'%i,rr.choice([(.32,.07,.04),(.05,.11,.15),(.40,.30,.17),(.05,.06,.07),(.09,.15,.12)]),.7),.003)
    for i in range(7):h=.20+.06*rr.random();box((.035+.02*rr.random(),.18,h),(1.0+i*.062,BY+.12,1.314+h/2),mat('fp%d'%i,rr.choice([(.40,.30,.17),(.05,.11,.15),(.30,.07,.04)]),.7),.003)
    lf=mat('leaf',(.045,.12,.05),.5);px,py=.80,BY+.14;lathe([(0,0),(.05,0),(.062,.10),(.055,.10),(.045,.02),(0,.02)],(px,py,1.315),mat('pot',(.45,.42,.38),.6))
    for i in range(22):
        a=i*2.4;L=.10+.13*rr.random();x1,y1=px+L*math.cos(a),py+.12+.5*L*math.sin(a);tube([(px,py,1.41),(px+.5*L*math.cos(a),py+.02,1.41+L*.7),(x1,max(BY+.05,y1-.1),1.41+L*(.9-1.3*(i%3==0)))],.0022,lf);lathe([(0,-.03),(.017,-.006),(.015,.01),(0,.034)],(x1,max(BY+.05,y1-.1),1.41+L*(.9-1.3*(i%3==0))),lf,10,(rr.random()*2,rr.random()*2,0))
    for x,w,h,c in((.98,.30,.40,(.50,.20,.08)),(1.36,.24,.32,(.08,.16,.19))):box((w,.02,h),(x,BY+.012,1.98),blk,.003);box((w-.03,.004,h-.03),(x,BY+.024,1.98),mat('pr%f'%x,(.5,.47,.42),.7),0);box((w*.5,.004,h*.42),(x,BY+.027,1.98),mat('pq%f'%x,c,.7),0)
    # desk and what is on it
    box((1.75,.80,.036),(.05,.42,.735),wood,.006);[box((.05,.05,.72),(.05+sx*.80,.42+sy*.33,.36),blk,.004) for sx in(-1,1) for sy in(-1,1)]
    b4=set(D.objects);ls=laptop()
    if cam=='phone':
        for o_ in set(D.objects)-b4:o_.visible_shadow=False      # let the light bars reach the phone
    mug=mat('mug',(.10,.20,.21),.35);mx,my=.44,.36;lathe([(0,0),(.034,0),(.040,.006),(.041,.085),(.038,.087),(.036,.082),(.035,.012),(0,.01)],(mx,my,DESK),mug);lathe([(0,0),(.0355,0)],(mx,my,DESK+.069),mat('cof',(.02,.009,.004),.08));tube([(mx+.041+.027*math.sin(a),my,.796+.027*math.cos(a)) for a in np.linspace(.25,math.pi-.25,16)],.0052,mug)
    pp=mat('pp',(.52,.49,.43),.8);nb=box((.155,.215,.014),(-.36,.16,DESK+.007),mat('nb',(.30,.055,.035),.6),.004,(0,0,.16));box((.145,.205,.002),(-.36,.16,DESK+.0155),pp,.0005,(0,0,.16));tube([(-.42,.08,DESK+.021),(-.33,.20,DESK+.021)],.0042,blk)
    # small desk lamp, off to the right, warm
    lx,ly=.72,.60;lathe([(0,0),(.075,0),(.075,.012),(.012,.018),(0,.018)],(lx,ly,DESK),blk);tube([(lx,ly,.76),(lx+.05,ly+.02,1.12),(lx-.12,ly-.04,1.32)],.0065,blk);lathe([(.022,.05),(.032,.045),(.078,-.045),(.075,-.045),(.028,.04)],(lx-.14,ly-.05,1.3),blk,rot=(.12,.35,0))
    # phone, flat on the desk, a little turned
    a=.04;c=Vector((.300,.175,DESK+.0045));box((.0762,.158,.0085),c,blk,.0038,(0,0,a),5);ph=quad(.0708,.1528,c+Vector((0,0,.0047)),mat('pscr',(.004,.004,.005),.10),(0,0,a))
    for o,on in((ls,cam!='phone'),(ph,cam=='phone')):
        if on:o.name='phone_screen';o.pass_index=7
    if cam not in('phone','side'):D.materials['pscr'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.004,.004,.005,1)
    # chair
    cb=mat('cb',(.03,.032,.036),.7,bump=.2,bs=300);y=-.40;box((.44,.05,.34),(0,y-.235,.70),cb,.024,(-.1,0,0),6);box((.46,.44,.07),(0,y+.02,.44),cb,.03,(0,0,0),5);tube([(0,y,.42),(0,y,.09)],.024,blk)
    tgt={'wide':(0,.36,1.02),'face':(0,.40,1.06),'side':(0,.42,1.03),'phone':(0,.42,1.03),'clock':(0,.42,1.03)}[cam]
    if mood.startswith('smile'):tgt=(.05,.80,1.20)
    if cam!='clock':person(look=tgt,hair=(.012,.009,.008),skin=(.47,.262,.168),hood=(.40,.345,.255),targets=SHAPE+MOOD[mood],beard=False,phones_=False,cache='desk',hooded=False,specs=mat('sp',(.018,.016,.016),.3))
    # ---- light: hard orange bars from outside, cold screen in front, dim blue room
    world((.10,.12,.18),.55);l=D.lights.new('s','SUN');l.energy={'clock':5.0,'wide':6.5,'face':5.0,'side':4.5,'phone':4.5}[cam];l.color=(1,.43,.13);l.angle=.006;o=D.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=SUN.to_track_quat('-Z','Y').to_euler()
    area((0,ls.location.y-.02,.90),(-math.pi/2-.15,0,0),.29,(.66,.80,1),{'side':1.2,'face':1.3}.get(cam,2.2),.18)
    if cam=='phone':area((.75,.55,1.25),(0,math.radians(50),0),.3,(.6,.75,1),1.6)
    area((1.2,1.4,2.4),(math.radians(-50),0,math.radians(150)),1.2,(.45,.60,1),10);area((1.6,-1.2,2.5),(0,math.radians(20),0),.9,(.50,.62,1),7)
    if cam=='wide':area((.2,1.9,1.9),(math.radians(-72),0,math.pi*0),.9,(.70,.80,1),7)
    if cam=='face':area((-.35,.55,1.38),(math.radians(-68),0,math.radians(-28)),.25,(.75,.86,1),1.6)
CAM={'wide':((.40,1.80,1.42),(.035,-.55,1.33),40,3.2),'clock':((-.24,-.62,1.84),(.03,BY,1.80),50,3.5),'phone':((.285,-.175,1.085),(.305,.148,.757),84,3.6),'face':((.40,.56,1.14),(.0,-.165,1.175),62,2.8),'side':((-.47,-.74,1.32),(.045,.30,.94),50,3.2)}
if __name__=='__main__':
    import time;t=time.time();name,cam,mood,w,h,spp=sys.argv[1:7];w,h=int(w),int(h)
    reset(w,h,int(spp));office(cam,mood);l,a,le,f=CAM[cam];s=bpy.context.scene;bpy.context.view_layer.update();o=D.objects.get('phone_screen')
    if cam in('wide','face'):e=max((s['eye_l'],s['eye_r']),key=lambda q:-(Vector(q)-Vector(l)).length);fd=(Vector(e)-Vector(l)).length*(.985 if cam=='face' else 1.05)
    elif cam=='clock':fd=(CK-Vector(l)).length
    else:fd=(o.matrix_world.translation-Vector(l)).length
    look(l,a,le,f,fd);bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wc
    P=lambda ob:[[wc(s,s.camera,ob.matrix_world@v.co).x*1152,(1-wc(s,s.camera,ob.matrix_world@v.co).y)*2048] for v in ob.data.vertices]
    json.dump(P(D.objects['clock_face'] if cam=='clock' else o),open(f'{name}.quad.json','w'));json.dump(P(D.objects['clock_face']),open(f'{name}.clock.json','w'))
    print('built',round(time.time()-t))
    if 'blink' in mood:
        e=[wc(s,s.camera,Vector(s[k])) for k in('eye_l','eye_r')];r=s.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x=max(0,min(q.x for q in e)-.09);r.border_max_x=min(1,max(q.x for q in e)+.09);r.border_min_y=min(q.y for q in e)-.035;r.border_max_y=max(q.y for q in e)+.045;json.dump([r.border_min_x,1-r.border_max_y,r.border_max_x,1-r.border_min_y],open(f'{name}.box.json','w'));render(f'/home/claude/movie/{name}.png');sys.exit()
    render(f'/home/claude/movie/{name}.png');print(name,'done',round(time.time()-t),'s')
    if w>1000:
        s.cycles.use_denoising=False;s.cycles.samples=1;s.cycles.max_bounces=0;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;s.camera.data.dof.use_dof=False;im=s.render.image_settings
        try:im.media_type='MULTI_LAYER_IMAGE'
        except Exception as e:print(e)
        im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True);import OpenEXR;ch={}
        for p in OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True).parts:ch.update(p.channels)
        g=lambda f:np.array(ch[[c for c in ch if f(c)][0]].pixels,np.float32);z=g(lambda c:'epth' in c or c.endswith('.Z') or c.endswith('.V'));np.save(f'zz_{name}.npy',z);i=[c for c in ch if 'ndex' in c];np.save(f'mm_{name}.npy',(np.array(ch[i[0]].pixels,np.float32)==7).astype(np.uint8)) if i else None
