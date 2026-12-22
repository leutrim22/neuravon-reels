from setb import *
def ext(dawn):
    con=mat('con',(.16,.17,.19),.85,bump=.35,bs=14);con2=mat('con2',(.095,.1,.115),.8,bump=.3,bs=18);fr=mat('fr',(.02,.02,.022),.4);gl=mat('gl',(.012,.018,.028),.06);rail=mat('rail',(.05,.05,.055),.35,1);cur=mat('cur',(.2,.19,.18),.9)
    warm=mat('warm',(0,0,0),1,emit=(1,.58,.26),es=3.2);cool=mat('cool',(0,0,0),1,emit=(.42,.65,1),es=5.5)
    fh,cw=3.0,3.5;cols=range(-3,4);rows=range(0,9);lit=(0,5);others={(-2,2),(2,7),(1,1),(-1,7),(3,4),(-3,5)} if dawn else set()
    for r in rows:
        z=r*fh;box((7*cw+.4,.35,.34),(0,-.06,z),con,.02)
        for c in cols:
            x=c*cw;bal=(c+r)%3==0
            box((.95,.3,fh),(x-cw/2,.02,z+fh/2),con2,.015);box((cw-.95,.22,.8 if not bal else .1),(x,.03,z+.55 if not bal else z+.2),con2,.01)
            w,h,zc=2.4,(1.75 if not bal else 2.35),z+(1.85 if not bal else 1.5)
            for dx in(-w/2,-.05,w/2):box((.07,.09,h),(x+dx,.1,zc),fr,.008)
            for dz in(-h/2,h/2):box((w,.09,.07),(x,.1,zc+dz),fr,.008)
            on=(c,r)==lit;o=(c,r) in others
            if not(on or o):quad(w,h,(x,.14,zc),gl);
            if not on and (c*7+r*3)%4==0:box((.55,.02,h-.1),(x-w/2+.32,.18 if not o else .13,zc),cur,.01)
            if o:quad(w,h,(x,.3,zc),warm)
            if on:
                box((w+.6,.02,h+.5),(x,2.6,zc),mat('in',(.09,.11,.15),.9),0);box((w+.6,2.6,.05),(x,1.3,z+2.85),mat('in2',(.1,.12,.16),.9),0);box((.05,2.6,h+.6),(x-w/2-.3,1.3,zc),mat('in3',(.1,.12,.16),.9),0);box((.05,2.6,h+.6),(x+w/2+.3,1.3,zc),mat('in4',(.1,.12,.16),.9),0)
                sk=mat('sk',(.01,.01,.012),1);figure((x+.2,.62,z+.32),sk,sk,step=.014);box((1.5,.5,.04),(x+.1,1.2,z+1.05),fr);box((.78,.03,.38),(x+.2,1.38,z+1.47),fr);quad(.76,.35,(x+.2,1.36,z+1.47),mat('sc',(0,0,0),1,img='/home/claude/movie/scr0.png',es=5))
                area((x+.2,1.3,z+1.5),(-math.pi/2,0,0),.8,(.42,.66,1),260);area((x+.9,1.6,z+2.1),(0,0,0),.25,(1,.55,.25),190);area((x,2.2,z+2.6),(-2.4,0,0),1.2,(.5,.68,1),120);area((x,-.15,z+1.8),(math.pi/2+.5,0,0),1.8,(.45,.65,1),60)
            if bal:
                box((cw-.9,1.15,.14),(x,-.62,z+.1),con,.015)
                for k in range(19):box((.02,.02,.95),(x-1.25+k*.139,-1.14,z+.64),rail,0)
                box((2.62,.05,.05),(x,-1.14,z+1.13),rail,.008)
                if (c+r)%2:box((.5,.35,.6),(x+.8,-.75,z+.47),con2,.03)
            elif (c*5+r)%4==1:box((.85,.34,.58),(x+.75,-.28,z+.6),mat('ac',(.35,.36,.37),.6),.02);
    for x in(-5.25,5.25):tube([(x,-.24,-1),(x,-.24,28)],.055,rail)
    if dawn:
        worldg((1,.5,.25),(.75,.45,.42),(.22,.28,.48),.6);l=D.lights.new('s','SUN');l.energy=6;l.color=(1,.6,.34);l.angle=.02;o=D.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=(1.25,.0,-1.05)
    else:
        worldg((.1,.08,.1),(.04,.06,.12),(.015,.03,.08),1.0);l=D.lights.new('s','SUN');l.energy=.5;l.color=(.45,.6,1);l.angle=.05;o=D.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=(.75,.0,.7);area((4,-6,1),(1.35,0,.4),2,(1,.5,.18),260)
if __name__=='__main__':
    name,mood,w,h,spp=sys.argv[1:6];w,h=int(w),int(h);reset(w,h,int(spp));ext(mood=='dawn');look((-3.6,-19,10.2),(.15,0,16.4),50)
    render(f'/home/claude/movie/{name}.png')
    if w>1000:depth(f'/home/claude/movie/{name}.npy',w,h)
