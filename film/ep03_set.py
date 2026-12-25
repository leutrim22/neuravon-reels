# Film 03 set: a small shoe shop at closing time. Counter with laptop and phone, wall of shoes, window to the street.
# python3 ep03_set.py <plate> <cam: phone|wide|side|sface> <mood lit|dark> <face proud|cold> <w> <h> <samples>
from setb import *
import setb,json,os,sys
from human import person,fabric
U='expression/units/caucasian/';FL=-.22
SHAPE=[('head/head-oval',.5),('chin/chin-width-decr',.35),('nose/nose-scale-horiz-decr',.3),('nose/nose-volume-decr',.3),('mouth/mouth-lowerlip-volume-incr',.35),('mouth/mouth-upperlip-volume-incr',.3),('neck/neck-scale-horiz-decr',.4),('neck/neck-scale-depth-decr',.3),('torso/torso-scale-horiz-decr',.45)]+[(f'armslegs/{s}-{p}arm-scale-{a}-decr',.6) for s in 'lr' for p in('upper','lower') for a in('horiz','depth')]+[(f'eyes/{s}-eye-scale-incr',.12) for s in 'lr']
MOOD={'proud':[(U+'mouth-corner-puller',.62),(U+'eye-left-opened-up',.34),(U+'eye-right-opened-up',.34),(U+'eyebrows-left-up',.12),(U+'eyebrows-right-up',.12)],
 'cold':[(U+'eyebrows-left-down',.30),(U+'eyebrows-right-down',.30),(U+'eyebrows-left-inner-up',.45),(U+'eyebrows-right-inner-up',.45),(U+'eye-left-opened-up',.42),(U+'eye-right-opened-up',.42),(U+'mouth-depression',.16)]}
for k in('proud','cold'):
    for q,w_ in(('_blink',1),('_blinkhalf',.52)):MOOD[k+q]=[(n,w) for n,w in MOOD[k] if 'opened-up' not in n]+[(U+'eye-left-closure',w_),(U+'eye-right-closure',w_)]      # same face, eyes shut
def shoe(kind):
    st=.0042;X,Y,Z=np.meshgrid(np.arange(-.06,.06,st),np.arange(-.15,.16,st),np.arange(-.005,.27 if kind=='boot' else .15,st),indexing='ij')
    el=lambda c,r:(np.sqrt(((X-c[0])/r[0])**2+((Y-c[1])/r[1])**2+((Z-c[2])/r[2])**2)-1)*min(r)
    def sm(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
    bend=.006*np.sin((Y+.13)*11);X=X+bend;d=el((0,.085,.030),(.043,.062,.036));d=sm(d,el((0,.0,.042),(.037,.085,.044)),.03);d=sm(d,el((0,-.085,.045),(.036,.046,.058)),.03)
    if kind=='boot':
        r=np.sqrt((X/.040)**2+((Y+.080-.03*np.clip(Z-.1,0,1))/.050)**2);sh=np.maximum((r-1)*.040,np.maximum(Z-.225,.04-Z));d=sm(d,sh,.035);ri=np.sqrt((X/.034)**2+((Y+.080-.03*np.clip(Z-.1,0,1))/.044)**2);d=np.maximum(d,-np.maximum((ri-1)*.034,.10-Z))
    else:
        d=sm(d,el((0,-.060,.070),(.034,.055,.036)),.03);top=.050+.045*np.clip((.03-Y)/.12,0,1)**1.2;d=np.maximum(d,-np.maximum(el((0,-.052,.095),(.027,.060,.055)),.03-Z));d=np.maximum(d,-np.maximum(.0,1) if 0 else Z-top-.012)
    d=np.maximum(d,.012-Z);w=.044-.010*np.exp(-((Y+.01)/.05)**2)-.004*(Y<-.03);oy=np.where(Y>.06,np.clip((Y-.06)/.090,0,1),np.where(Y<-.09,np.clip((-.09-Y)/.045,0,1),0));sole=np.maximum(np.abs(X)-w*np.sqrt(np.clip(1-oy**2.4,0,1)),Z-(.018 if kind!='boot' else .022));sole=np.maximum(sole,-Z)
    if kind=='boot':sole=np.maximum(sole,-np.maximum(np.abs(Y+.020)-.028,Z-.010))
    out=[]
    for f in(d,sole):
        v,t,_,_=marching_cubes(np.pad(f,1,constant_values=.05),0,spacing=(st,)*3);out.append((v+np.array([-.06-st,-.15-st,-.005-st]),t[:,::-1]))
    return out
SH={}
def put_shoe(kind,loc,rz,up,so,k=1.):
    if kind not in SH:
        SH[kind]=[]
        for v,t in shoe(kind):me=D.meshes.new('shoe');me.from_pydata((v*1.0).tolist(),[],t.tolist());me.update();me.polygons.foreach_set('use_smooth',[True]*len(t));SH[kind].append(me)
    for me,m in zip(SH[kind],(up,so)):o=add(me.copy(),'shoe',m,loc,(0,0,rz));o.scale=(k,k,k);q=o.modifiers.new('s','SMOOTH');q.factor=.5;q.iterations=3
    if kind=='sneak':      # laces
        c,s=math.cos(rz),math.sin(rz)
        for i in range(4):
            y=.052-.020*i;z=.066+.0085*i;pts=[(-.017,y,z-.004),(0,y+.002,z+.003),(.017,y,z-.004)];tube([(loc[0]+k*(a*c-b*s),loc[1]+k*(a*s+b*c),loc[2]+k*e) for a,b,e in pts],.0019*k,so)
def shoebox(loc,rz,c,lab,sz=(.20,.32,.115)):
    x,y,z=loc;w,d,h=sz;box((w,d,h-.028),(x,y,z+(h-.028)/2),c,.002,(0,0,rz));box((w+.006,d+.006,.030),(x,y,z+h-.015),c,.002,(0,0,rz))
    for s in(-1,1):a=rz;o=box((.075,.0012,.040),(x-math.sin(a)*s*(d/2+.0004),y+math.cos(a)*s*(d/2+.0004),z+(h-.028)*.52),lab,0,(0,0,rz))
def laptop(ly,al,blk):
    box((.325,.225,.013),(0,ly,.7605),al,.0055,(0,0,0),5);kb=mat('key',(.02,.02,.022),.5);box((.285,.105,.0015),(0,ly+.035,.7672),mat('well',(.05,.05,.053),.6),0)
    for r in range(5):
        for c in range(14):box((.0165,.0165,.0022),(-.130+c*.02,ly-.006+r*.0202,.7685),kb,.0008)
    box((.105,.066,.0008),(0,ly-.066,.7672),mat('pad',(.36,.37,.39),.3,.8),.0003);tl=math.radians(17);R=Matrix.Rotation(-tl,3,'X');h=Vector((0,ly+.112,.769));c=h+R@Vector((0,0,.108));box((.325,.006,.215),c,al,.0025,(-tl,0,0),4);box((.318,.0012,.208),c+R@Vector((0,-.0032,0)),blk,0,(-tl,0,0))
    return quad(.304,.190,c+R@Vector((0,-.0042,.002)),mat('ls',(.004,.004,.005),.22),(math.pi/2-tl,0,0))
PX,PY=.45,.30
def shop(cam,mood,face):
    dark=mood=='dark';r=random.Random(12);wall=mat('wall',(.055,.085,.075),.9,bump=.12,bs=28);wood=mat('wood',(.26,.145,.075),.42,bump=.12,bs=9);wd=mat('wd',(.11,.06,.034),.5,bump=.1,bs=8);blk=mat('blk',(.012,.012,.014),.35);al=mat('al',(.42,.43,.45),.34,.9);brass=mat('brass',(.60,.38,.14),.3,1);fr=mat('fr',(.03,.034,.034),.4)
    box((5.2,7,.05),(0,.6,FL-.025),mat('fl',(.17,.105,.06),.38,bump=.1,bs=5),0);box((5.2,7,.05),(0,.6,2.62),mat('ce',(.30,.29,.27),.95),0)
    box((5.2,.1,2.9),(0,-2.05,1.2),wall,0)
    for s in(-1,1):box((.1,7,2.9),(s*2.45,.6,1.2),wall,0)
    # wall of shoes behind the counter
    led=mat('led',(0,0,0),1,emit=(1,.62,.30),es=0 if dark else 3.6);cs=[mat('bx%d'%i,c,.75) for i,c in enumerate([(.46,.33,.20),(.55,.52,.46),(.05,.11,.09),(.28,.045,.04),(.09,.12,.17)])];lab=mat('lab',(.62,.60,.55),.7)
    ups=[mat('up%d'%i,c,ro,bump=.06,bs=90) for i,(c,ro) in enumerate([((.30,.13,.05),.38),((.025,.022,.022),.3),((.58,.55,.50),.6),((.33,.05,.035),.45),((.06,.10,.17),.6),((.44,.27,.12),.55)])];so=mat('sole',(.60,.57,.50),.7);sd=mat('soled',(.05,.032,.022),.6)
    zs=(.12,.52,.92,1.32,1.72,2.12);box((4.5,.02,2.5),(0,-1.98,1.05),wd,0)
    for z in zs:
        box((4.5,.34,.026),(0,-1.82,z),wood,.003)
        if z>.2:box((4.4,.012,.008),(0,-1.665,z-.018),led,0)
    for x in(-2.25,-1.35,-.45,.45,1.35,2.25):box((.026,.34,2.4),(x,-1.82,1.0),wood,.003)
    for zi,z in enumerate(zs):
        for b in range(5):
            x0=-1.8+b*.9;t=(zi*2+b*3+zi*b)%5
            if t in(0,3) or z<.2:
                for k in range(3):
                    x=x0-.275+k*.275;n=r.choice((2,2,1,2))
                    for j in range(n):shoebox((x+r.uniform(-.006,.006),-1.82,z+.013+j*.117),r.uniform(-.04,.04),r.choice(cs),lab)
                    if n==1 and r.random()<.8:put_shoe('sneak',(x,-1.80,z+.013+.117),2.6+r.uniform(-.2,.2),r.choice(ups),so,.92)
            else:
                kd='boot' if t==1 and z<1.9 else 'sneak' if t in(1,2) else 'low';u=r.choice(ups);
                for k in range(3):
                    x=x0-.27+k*.27
                    if k==1:u=r.choice(ups)
                    for e in(-1,1):put_shoe('boot' if kd=='boot' else 'sneak',(x+e*.052,-1.80+.012*e,z+.013),math.pi*.0+r.uniform(-.08,.08)+(.35 if kd!='boot' else .22),u,sd if kd=='boot' else so,.95)
    # counter
    box((2.1,.66,.036),(0,.32,.735),wood,.006);box((2.04,.60,.93),(0,.32,.25),mat('cnt',(.045,.075,.066),.55),.004)
    for i in range(24):box((.012,.012,.90),(-.98+i*.0852,.625,.26),wd,.002)
    ls=laptop(.155,al,blk)
    # phone on a small stand
    tl=math.radians(20);R=Matrix.Rotation(-tl,3,'X');nz=.753;c=Vector((PX,PY,nz+.098));box((.0762,.0085,.158),c,blk,.0038,(-tl,0,0),5);ph=quad(.0708,.1528,c+R@Vector((0,-.0047,0)),mat('pscr',(.004,.004,.005),.10),(math.pi/2-tl,0,0))
    box((.10,.075,.012),(PX,PY+.025,nz+.006),brass,.005);box((.06,.008,.10),c+R@Vector((0,.012,-.03)),brass,.003,(-tl,0,0))
    q=ls if cam=='side' else ph;q.name='phone_screen';q.pass_index=7
    # on the counter: boxes, a pair waiting to be packed, tape, card reader, pen cup
    shoebox((-.66,.36,nz),.10,cs[2],lab);shoebox((-.655,.365,nz+.117),-.03,cs[0],lab);shoebox((-.665,.355,nz+.234),.14,cs[1],lab)
    shoebox((.78,.40,nz),-.12,cs[3],lab);[put_shoe('sneak',(.735+.10*e,.37+.02*e,nz+.117),2.75,ups[2],so,.92) for e in(0,1)]
    if cam!='side':[put_shoe('boot',(-.34+.10*e,.47-.02*e,nz),2.7,ups[0],sd,.95) for e in(0,1)]
    if cam=='phone':[put_shoe('sneak',(PX+.150+.105*e,PY+.13+.03*e,nz),2.5+.12*e,ups[3],so,.95) for e in(0,1)]
    lathe([(0,0),(.034,0),(.036,.09),(.033,.09),(.031,.006),(0,.006)],(.27,.50,nz),brass);[tube([(.27+.01*i,.50,nz+.01),(.27+.02*math.cos(i*2.),.50+.02*math.sin(i*2.),nz+.15)],.0033,m) for i,m in enumerate((blk,cs[3],lab))]
    # front: display table, bench, window, door, street
    box((1.0,.5,.03),(-.75,1.95,.30),wood,.004);[box((.04,.04,.5),(-.75+sx*.45,1.95+sy*.2,.04),blk,.003) for sx in(-1,1) for sy in(-1,1)]
    for i in range(4):
        for e in(-1,1):put_shoe('boot' if i%2 else 'sneak',(-1.08+i*.23+e*.05,1.95,.315),.3,ups[(i*2+1)%6],sd if i%2 else so)
    for w,x,h,z in((.35,-2.2,2.9,1.2),(.18,.66,2.9,1.2),(.6,2.1,2.9,1.2)):box((w,.1,h),(x,3.0,z),wall,0)
    box((2.6,.1,.45),(-.7,3.0,FL+.22),wall,0);box((4.6,.1,.45),(0,3.0,2.42),wall,0)
    for x in(-2.02,-.72,.57,.77,1.79):box((.05,.09,2.1),(x,2.97,1.15 if x<.6 else .95),fr,.004)
    for x,w in((-.72,2.6),(1.28,1.05)):box((w,.09,.05),(x,2.97,2.19),fr,.004)
    box((2.6,.09,.05),(-.72,2.97,.25),fr,.004);box((1.05,.09,.18),(1.28,2.97,FL+.09),fr,.004);tube([(.86,2.86,.75),(.86,2.86,1.15)],.012,brass)
    box((.26,.012,.16),(1.30,2.90,1.42),mat('sgn',(.62,.60,.54),.6),.004);tube([(1.20,2.9,1.50),(1.30,2.9,1.62),(1.40,2.9,1.50)],.002,blk)
    if cam in('phone','side'):
        quad(40,16,(0,26,6),mat('sky',(0,0,0),1,emit=(.10,.16,.34),es=.9 if not dark else .55));box((40,26,.05),(0,16.1,FL-.10),mat('road',(.018,.02,.026),.16,bump=.25,bs=5),0);rr=random.Random(5);bd=mat('bld',(.03,.035,.05),.9)
        for i in range(9):
            x=-10+i*2.5;h=rr.uniform(4,8);box((2.4,3,h),(x,19,h/2-.3),bd,0)
            for a in range(3):
                for b in range(int(h/1.3)):
                    if rr.random()<.42:quad(.45,.7,(x-.75+a*.75,17.45,1.6+b*1.25),mat(f'wn{i}{a}{b}',(0,0,0),1,emit=rr.choice([(1,.62,.3),(1,.8,.55),(.65,.8,1)]),es=rr.uniform(1,2.4)))
        for i in range(30):x=-7+i*.48+rr.uniform(-.3,.3);z=rr.choice((.35,.5,.42,2.6,3.1,1.3));lathe([(.06*math.sin(a),-.09*math.cos(a)) for a in np.linspace(.01,3.13,12)],(x,rr.uniform(8,14),z),mat(f'bk{i}',(0,0,0),1,emit=rr.choice([(1,.42,.10),(1,.07,.03),(1,.52,.20),(1,.50,.16),(.25,.75,.9)]),es=9),16)
    # lamps
    for x in(-.55,.55):
        tube([(x,.42,1.92),(x,.42,2.6)],.004,blk);lathe([(.022,.13),(.04,.11),(.135,0),(.131,0),(.036,.10)],(x,.42,1.80),mat('ls%f'%x,(.05,.085,.075),.35),48);lathe([(.034*math.sin(a),-.034*math.cos(a)) for a in np.linspace(.001,3.14,16)],(x,.42,1.825),mat('bb%f'%x,(.3,.28,.25),.3,emit=(1,.70,.40),es=0 if dark else 24),20)
        if not dark:area((x,.42,1.79),(0,0,0),.20,(1,.76,.52),11)
    if cam!='phone':
        person(look=((-.02,.9,1.13) if cam=='wide' else (0,.32,.97)) if cam!='sface' else ((.22,.62,1.19) if face[:5]=='proud' else (.36,.40,1.04)),lean=5 if cam!='sface' else 4,female=True,updo=True,beard=False,phones_=False,hooded=False,cache='shop',hair=(.020,.0085,.005),skin=(.50,.285,.205),lips=(.40,.125,.105),hood=(.035,.105,.115),gold=mat('gold',(.8,.5,.18),.25,1),targets=SHAPE+MOOD[face])
        tube([(0,-.42,FL),(0,-.42,.40)],.03,blk);lathe([(0,.40),(.17,.41),(.17,.45),(0,.46)],(0,-.42,0),wd)
    if dark:
        world((.020,.032,.062),.55);area((-1.2,4.6,2.6),(-1.25,0,-.28),1.2,(1,.58,.25),210);area((.6,3.4,1.5),(-math.pi/2,0,0),2.2,(.35,.50,1),20,1.6);area(c+R@Vector((0,-.012,0)),(math.pi/2-tl+math.pi,0,0),.07,(.62,.74,1),.45,.15)
    else:
        world((.10,.085,.075),.55);area((0,2.7,1.6),(-math.pi/2,0,0),2.4,(.40,.52,.95),14,1.6);area((0,-1.1,2.4),(0,0,0),2.6,(1,.76,.52),17,.7)
        if cam!='phone':area((-1.25,1.0,1.75),(-1.05,0,-.85),.8,(1,.82,.64),7)
        if cam=='sface' and face[:4]=='cold':area((PX,PY-.05,.90),(-math.pi/2-.45,0,-.35),.12,(.60,.76,1),2.0,.18)
CAM={'phone':((PX-.055,PY-.62,.975),(PX+.012,PY-.0,.848),76,3.6),'wide':((.62,2.05,1.42),(-.03,-.2,.98),36,2.8),'side':((.50,-.74,1.31),(-.035,.30,.93),50,3.2),'sface':((.46,.60,1.165),(.030,-.165,1.165),60,2.4)}
if __name__=='__main__':
    import time;t=time.time();name,cam,mood,face,w,h,spp=sys.argv[1:8];w,h=int(w),int(h)
    reset(w,h,int(spp));shop(cam,mood,face);l,a,le,f=CAM[cam];o=D.objects.get('phone_screen');bpy.context.view_layer.update()
    fd=(o.matrix_world.translation-Vector(l)).length if cam in('phone','side') else (Vector(bpy.context.scene['eye_r'])-Vector(l)).length*.985;look(l,a,le,f,fd);s=bpy.context.scene;bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wc
    json.dump([[wc(s,s.camera,o.matrix_world@v.co).x*1152,(1-wc(s,s.camera,o.matrix_world@v.co).y)*2048] for v in o.data.vertices],open(f'{name}.quad.json','w'))
    print('built',round(time.time()-t))
    if 'blink' in face:      # only the eye area is rendered; ep03.py blends it onto the open-eyed plate
        e=[wc(s,s.camera,Vector(bpy.context.scene[k])) for k in('eye_l','eye_r')];r=s.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x=min(q.x for q in e)-.07;r.border_max_x=max(q.x for q in e)+.07;r.border_min_y=min(q.y for q in e)-.035;r.border_max_y=max(q.y for q in e)+.045;json.dump([r.border_min_x,1-r.border_max_y,r.border_max_x,1-r.border_min_y],open(f'{name}.box.json','w'));render(f'/home/claude/movie/{name}.png');sys.exit()
    render(f'/home/claude/movie/{name}.png');print(name,'done',round(time.time()-t),'s')
    if w>1000:       # sharp depth and screen mask for the camera move
        s.cycles.use_denoising=False;s.cycles.samples=1;s.cycles.max_bounces=0;vl=s.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;s.camera.data.dof.use_dof=False;im=s.render.image_settings
        try:im.media_type='MULTI_LAYER_IMAGE'
        except Exception as e:print(e)
        im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True);import OpenEXR;ch={}
        for p in OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True).parts:ch.update(p.channels)
        g=lambda f:np.array(ch[[c for c in ch if f(c)][0]].pixels,np.float32);z=g(lambda c:'epth' in c or c.endswith('.Z') or c.endswith('.V'));np.save(f'zz_{name}.npy',z);i=[c for c in ch if 'ndex' in c];np.save(f'mm_{name}.npy',(np.array(ch[i[0]].pixels,np.float32)==7).astype(np.uint8)) if i else None
