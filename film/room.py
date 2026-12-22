from setb import *
from human import person
import json
def room(scr=0,mood='night',who=None,phone=True,dim=1.,scrp=1.):
    dawn=mood=='dawn'
    wall=mat('wall',(.075,.085,.105),.9,bump=.25,bs=25);wood=mat('wood',(.09,.05,.03),.42,bump=.12,bs=9);blk=mat('blk',(.012,.012,.014),.38);met=mat('met',(.5,.5,.52),.3,1);fl=mat('fl',(.05,.036,.028),.35,bump=.1,bs=6)
    hood=mat('hood',(.05,.056,.068),.95,bump=.22,bs=900,sheen=.15);dark=mat('dark',(.004,.004,.005),1);skin=mat('skin',(.42,.24,.17),.5,bump=.08,bs=120);led=mat('led',(0,0,0),1,emit=(.05,1,.45),es=9)
    box((6,6,.05),(0,-1,-.025),fl,0);box((6,.12,.86),(0,1.06,.43),wall,0);box((6,.12,.5),(0,1.06,2.95),wall,0)
    for s in(-1,1):box((1.4,.12,3.2),(s*2.05,1.06,1.6),wall,0);box((.08,6,3.2),(s*2.3,-1,1.6),wall,0)
    box((6,6,.05),(0,-1,3.2),wall,0)
    for x in(-1.35,-.45,.45,1.35):box((.045,.07,1.84),(x,1.04,1.78),blk,.004)
    for z in(.87,2.7):box((2.75,.09,.05),(0,1.03,z),blk,.004)
    box((2.0,.78,.036),(0,.46,.735),wood,.006)
    for s in(-1,1):box((.045,.7,.72),(s*.94,.46,.36),blk,.004)
    # curved-wide monitor
    sm=mat('scr',(0,0,0),.25,img=f'//scr{scr}.png' if False else f'/home/claude/movie/scr{scr}.png',es=2.6 if not dawn else 1.6)
    box((.86,.03,.385),(0,.615,1.14),blk,.008);quad(.835,.359,(0,.5985,1.142),sm);box((.05,.05,.22),(0,.66,.9),met,.01);box((.26,.18,.012),(0,.64,.76),met,.005)
    # keyboard, mouse, mug, books, plant, lamp
    kb=mat('key',(.03,.033,.04),.5);box((.36,.13,.018),(0,.2,.764),blk,.005)
    for r in range(5):
        for c in range(14):
            k=box((.0205,.0195,.011),(-.156+c*.024,.152+r*.0235,.778),led if (r,c) in((4,0),) else kb,.0025)
    lathe([(0,.0),(.036,0),(.04,.006),(.041,.09),(.038,.092),(.036,.088),(.035,.012),(0,.01)],(.37,.22,.754),mat('mug',(.62,.6,.56),.28));lathe([(0,0),(.0355,0)],(.37,.22,.828),mat('cof',(.02,.009,.004),.08))
    tube([(.37+.041+.028*math.sin(a),.22,.80+.028*math.cos(a)) for a in np.linspace(.25,math.pi-.25,16)],.0055,mat('mug2',(.62,.6,.56),.28))
    for i,(c,w) in enumerate([((.35,.08,.05),.2),((.08,.16,.22),.185),((.5,.42,.3),.17)]):box((w,.14,.026),(-.66,.36,.767+i*.027),mat('bk%d'%i,c,.7),.003,(0,0,.12*i-.1))
    pot=(-.76,.68,.753);lathe([(0,0),(.055,0),(.07,.11),(.062,.11),(.05,.02),(0,.02)],pot,mat('pot',(.35,.18,.11),.8));lf=mat('leaf',(.05,.16,.06),.45)
    for i in range(15):
        a=i*2.4;h=.18+.02*i%.22;L=.16+.05*math.sin(i);v=[];
        for t in np.linspace(0,1,9):
            w=.036*math.sin(math.pi*t**.8);cx=L*t;cz=.1+h*(t**.7)*1.3-.16*t*t
            for s in(-1,1):v.append((pot[0]+cx*math.cos(a)-s*w*math.sin(a),pot[1]+cx*math.sin(a)*.7+s*w*math.cos(a),pot[2]+cz+(.008 if s>0 else 0)))
        me=D.meshes.new('lf');me.from_pydata(v,[],[(2*k,2*k+1,2*k+3,2*k+2) for k in range(8)]);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];add(me,'lf',lf)
    lx,ly=.74,.6;lathe([(0,0),(.075,0),(.075,.012),(.012,.018),(0,.018)],(lx,ly,.753),blk);tube([(lx,ly,.76),(lx+.05,ly+.02,1.12),(lx-.12,ly-.04,1.32)],.0065,blk)
    lathe([(.022,.05),(.032,.045),(.078,-.045),(.075,-.045),(.028,.04)],(lx-.14,ly-.05,1.3),blk,rot=(.12,.35,0));bl=lathe([(0,.026),(.02,.018),(.026,0),(.02,-.018),(0,-.026)],(lx-.14,ly-.05,1.285),mat('bulb',(0,0,0),1,emit=(1,.55,.22),es=0 if dawn else 90))
    if phone:
        px,py,pr=.285,.165,-.16;box((.076,.158,.008),(px,py,.7575),blk,.006,(0,0,pr),5);quad(.0705,.1525,(px,py,.7618),mat('pscr',(0,0,0),.12,emit=(.55,.62,.75) if dawn else (.35,.45,.65),es=.22),(0,0,pr)).name='phone_screen';area((px,py,.775),(math.pi,0,0),.07,(.6,.75,1),.55 if not dawn else .1,.14)
    for i in range(15):
        a=i/14;lathe([(0,.016),(.014,.005),(.014,-.006),(0,-.016)],(2.2,-.5-2.3*a,1.86+.13*math.cos(a*12.5)),mat('fairy',(0,0,0),1,emit=(1,.6,.26),es=2 if dawn else 26),n=10)
    for z_ in(1.0,1.36):
        box((.26,1.5,.025),(2.12,-2.05,z_),wood)
        for i in range(15):h=.17+.08*random.random();box((.18,.028+.02*random.random(),h),(2.12,-2.7+i*.075,z_+.0125+h/2),mat('c%d'%i,random.choice([(.3,.08,.05),(.05,.12,.2),(.4,.33,.22),(.05,.06,.07)]),.7),.002)
    # depth behind him: shelf, books, a warm lamp
    box((2.6,.32,.03),(.2,-3.7,1.15),wood);box((2.6,.32,.03),(.2,-3.7,1.65),wood)
    for i in range(26):
        h=.2+.09*random.random();box((.03+.02*random.random(),.2,h),(-1.0+i*.085,-3.7,(1.165 if i%2 else 1.665)+h/2),mat('b%d'%i,random.choice([(.3,.08,.05),(.05,.12,.2),(.4,.33,.22),(.05,.06,.07),(.1,.2,.15)]),.7),.002)
    tube([(1.9,-1.75,0),(1.9,-1.75,1.42)],.012,blk);lathe([(.09,.16),(.15,-.12)],(1.9,-1.75,1.47),mat('shade',(.9,.6,.35),.8,emit=(1,.52,.2),es=.3 if dawn else 5))
    if not dawn:area((1.6,-1.5,1.55),(-1.2,0,-2.3),.4,(1,.55,.25),14)
    if not dawn:area((lx-.15,ly-.055,1.25),(.12,.35,0),.09,(1,.55,.25),11)
    # chair
    cb=mat('cb',(.02,.021,.025),.6,bump=.2,bs=300);y=-.40
    box((.44,.05,.36),(0,y-.215,.72),cb,.024,(-.1,0,0),6);box((.46,.44,.07),(0,y+.02,.44),cb,.03,(0,0,0),5);box((.05,.03,.35),(0,y-.24,.55),blk,.01);tube([(0,y,.42),(0,y,.09)],.024,met)
    for i in range(5):a=i*1.2566+.3;tube([(0,y,.1),(.29*math.cos(a),y+.29*math.sin(a),.055)],.016,blk)
    person(phm=blk,led=led,cache='desk',**(who or {}))
    if dawn:worldg((1.0,.42,.16),(.9,.46,.36),(.25,.3,.5),.85);area((-1.0,3.2,2.3),(-1.25,0,-.3),2.6,(1,.62,.36),260);area((0,1.5,1.9),(-math.pi/2,0,0),2.4,(1,.72,.62),26,1.6)
    else:worldg((.16,.10,.09),(.035,.055,.11),(.012,.028,.075),1.0);area((0,1.35,1.95),(-math.pi/2,0,0),2.5,(.38,.55,1),42,1.6);area((-1.5,.5,2.3),(-.75,-.75,0),.5,(.4,.6,1),16)
    c={0:(.62,.78,1),1:(1,.12,.08),2:(.55,1,.14)}[scr];area((0,.58,1.14),(-math.pi/2,0,0),.8,c,(12 if scr!=1 else 13)*scrp*(1 if not dawn else .4),.34)
    area((0,-3.4,2.9),(.9,0,0),2,(.34,.46,.85),9 if not dawn else 14)
    city(48,dawn,190)
CAM={'back':((.34,-2.35,1.5),(.0,.35,1.17),40,2.2,2.02),'desk':((.80,-.10,1.06),(.2,.27,.80),46,1.5,.63),'side':((-.74,-1.42,1.54),(-.045,.30,1.10),45,2.8,1.85),'hands':((-.36,.56,1.03),(.015,.16,.80),58,2,None),'face':((-.66,.50,1.225),(-.012,-.165,1.20),66,2.6,None),'phone':((.27,-.13,1.10),(.285,.165,.762),78,2.4,None)}
if __name__=='__main__':
    name,shot,scr,mood,w,h,spp=sys.argv[1:8];dim=float(sys.argv[8]) if len(sys.argv)>8 else 1;scrp=float(sys.argv[9]) if len(sys.argv)>9 else 1;w,h=int(w),int(h);reset(w,h,int(spp));room(int(scr),mood,scrp=scrp)
    if dim!=1:
        for l in D.lights:l.energy*=dim
        [n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'][0].inputs[1].default_value*=dim
    l,a,le,f,fd=CAM[shot];look(l,a,le,f,fd)
    if shot=='face':
        e=Vector(bpy.context.scene['eye_l']);bpy.context.scene.camera.data.dof.focus_distance=(e-Vector(l)).length*.985;area((-.30,.52,1.30),(-1.35,0,-.35),.16,(.66,.82,1),2.6/dim*dim,.16)
    import time;t=time.time();
    from bpy_extras.object_utils import world_to_camera_view as wc
    sc=bpy.context.scene;bpy.context.view_layer.update();o=D.objects.get('phone_screen')
    if o:json.dump([[wc(sc,sc.camera,o.matrix_world@v.co).x*w,(1-wc(sc,sc.camera,o.matrix_world@v.co).y)*h] for v in o.data.vertices],open(f'/home/claude/movie/{name}.quad.json','w'))
    render(f'/home/claude/movie/{name}.png');print(name,'render',round(time.time()-t),'s')
    s_=bpy.context.scene
    if w>1000:depth(f'/home/claude/movie/{name}.npy',w,h)
