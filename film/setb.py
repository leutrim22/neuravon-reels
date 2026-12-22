import bpy,numpy as np,math,random,sys
from mathutils import Vector,Matrix
from skimage.measure import marching_cubes
random.seed(4);D=bpy.data
def reset(w,h,spp):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=4;c.sample_clamp_indirect=4;c.caustics_reflective=False;c.caustics_refractive=False
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.threads_mode='AUTO';s.view_settings.view_transform='AgX';s.view_settings.exposure=.55
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print(e)
    s.world=D.worlds.new('w');s.world.use_nodes=True;return s
def world(col,st):
    n=bpy.context.scene.world.node_tree.nodes;b=n.get('Background') or n.new('ShaderNodeBackground');b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=st
    o=n.get('World Output') or n.new('ShaderNodeOutputWorld');bpy.context.scene.world.node_tree.links.new(b.outputs[0],o.inputs[0])
def worldg(lo,mid,hi,st):
    world(hi,st);nt=bpy.context.scene.world.node_tree;c=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');k=nt.nodes.new('ShaderNodeValToRGB');e=k.color_ramp.elements;e[0].position=0;e[0].color=(*lo,1);e[1].position=.55;e[1].color=(*hi,1);q=e.new(.14);q.color=(*mid,1)
    bg=[n for n in nt.nodes if n.type=='BACKGROUND'][0];nt.links.new(c.outputs['Generated'],s.inputs[0]);nt.links.new(s.outputs[2],k.inputs[0]);nt.links.new(k.outputs[0],bg.inputs[0])
def mat(name,col,rough=.6,metal=0,emit=None,es=0,bump=0,bs=60,img=None,sheen=0,trans=0):
    m=D.materials.new(name);m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    if emit:p.inputs['Emission Color'].default_value=(*emit,1);p.inputs['Emission Strength'].default_value=es
    if sheen:p.inputs['Sheen Weight'].default_value=sheen
    if trans:p.inputs['Transmission Weight'].default_value=trans
    if bump:
        t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bs;t.inputs['Detail'].default_value=6;b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.01;co=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(co.outputs['Object'],t.inputs['Vector']);nt.links.new(t.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal'])
    if img:
        t=nt.nodes.new('ShaderNodeTexImage');t.image=D.images.load(img,check_existing=True);nt.links.new(t.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=es
    return m
def add(me,name,m,loc=(0,0,0),rot=(0,0,0)):
    o=D.objects.new(name,me);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    if m:me.materials.append(m)
    return o
def box(sz,loc,m,bev=.004,rot=(0,0,0),seg=2):
    x,y,z=[a/2 for a in sz];v=[(sx*x,sy*y,sz_*z) for sx in(-1,1) for sy in(-1,1) for sz_ in(-1,1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=D.meshes.new('b');me.from_pydata(v,[],f);me.update();o=add(me,'box',m,loc,rot)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg
    return o
def lathe(pr,loc,m,n=48,rot=(0,0,0)):
    v=[];f=[]
    for r,z in pr:v+=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    for k in range(len(pr)-1):f+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
    me=D.meshes.new('l');me.from_pydata(v,[],f);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];return add(me,'lathe',m,loc,rot)
def tube(pts,r,m):
    c=D.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    return add(c,'tube',m)
def quad(w,h,loc,m,rot=(math.pi/2,0,0)):
    me=D.meshes.new('q');me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[i],'uv',c) for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)])];me.update();return add(me,'quad',m,loc,rot)
def area(loc,rot,sz,col,p,sy=None):
    l=D.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sz;l.size_y=sy or sz;l.color=col;l.energy=p;o=D.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.visible_camera=False;return o
def look(loc,at,lens,f=None,fd=None):
    c=D.cameras.new('c');o=D.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;d=Vector(at)-Vector(loc);o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=fd or d.length;c.dof.aperture_blades=0
    bpy.context.scene.camera=o;return o
# ---- the figure, sculpted from smooth distance fields
def figure(loc,hoodie,skin,lean=0,step=.0068):
    X,Y,Z=np.meshgrid(np.arange(-.46,.46,step),np.arange(-.3,.72,step),np.arange(.36,1.56,step),indexing='ij');P=np.stack([X,Y,Z],-1)
    def el(c,r):q=(P-np.array(c))/np.array(r);k=np.linalg.norm(q,axis=-1);return (k-1)*min(r)
    def cap(a,b,r,r2=None):
        a,b=np.array(a),np.array(b);ba=b-a;h=np.clip(((P-a)@ba)/(ba@ba),0,1);return np.linalg.norm(P-a-h[...,None]*ba,axis=-1)-(r+(r2-r if r2 else 0)*h)
    def sm(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
    d=el((0,0,.80),(.2,.145,.34));d=sm(d,el((0,-.02,.52),(.2,.18,.12)),.08);d=sm(d,cap((-.155,.03,1.045),(.155,.03,1.045),.082),.09)
    for s in(-1,1):
        d=sm(d,cap((s*.2,.035,1.03),(s*.3,.13,.83),.072,.062),.05);d=sm(d,cap((s*.3,.13,.83),(s*.15,.41,.80),.06,.046),.035);d=sm(d,cap((s*.1,.03,.52),(s*.14,.42,.5),.085,.075),.05)
    d=sm(d,el((0,.0,1.125),(.15,.125,.06)),.05)
    hood=el((0,.05,1.318),(.128,.158,.166));hood=sm(hood,el((0,-.10,1.385),(.034,.055,.06)),.12);hood=sm(hood,el((0,-.075,1.215),(.118,.085,.06)),.05)
    roll=np.sqrt((np.sqrt((X/1.15)**2+((Y-.02))**2)-.125)**2+(Z-1.128-.12*(Y-.02)-.012*np.sin(9*X))**2)-.031;hood=sm(hood,roll,.018)
    d=sm(d,hood,.045)
    # folds: stretched, turbulent creases
    wob=np.sin(5*X+2*np.sin(6*Z))+.7*np.sin(8*Y+3*X)
    n=.0105*np.sin(30*Z+3.2*wob+16*np.abs(X))*np.exp(-((Z-.86)/.16)**2)*(.35+np.clip(np.abs(X)*4,0,1))
    n+=.007*np.sin(44*(Z-.55*np.abs(X))+2.6*wob)*np.exp(-((Z-.62)/.1)**2)
    n+=.0085*np.sin(60*np.abs(X)+22*(Y+Z)+2*wob)*np.exp(-((Z-1.0)/.09)**2)*(np.abs(X)>.06)
    n+=.0075*np.sin(46*Z-26*Y+2.2*wob)*np.exp(-((Z-1.235)/.055)**2)+.004*np.sin(30*Y+18*Z+3*np.sin(12*X))*(Z>1.27)
    n+=.0075*np.sin(70*Y+20*np.abs(X))*np.exp(-((Z-.81)/.05)**2)*(np.abs(X)>.13)*(Y>.12)
    n+=-.0045*np.exp(-(X/.0055)**2)*(Z>1.2)*(Y<.12)
    d=d+n;d=np.maximum(d,-el((0,.195,1.3),(.088,.135,.122)))
    head=el((0,.075,1.3),(.078,.098,.118));head=sm(head,el((0,.17,1.29),(.014,.024,.022)),.02)
    out=[]
    for f,m,nm in((d,hoodie,'hoodie'),(head,skin,'head')):
        v,t,_,_=marching_cubes(f,0,spacing=(step,)*3);v+=np.array([-.46,-.3,.36]);me=D.meshes.new(nm);me.from_pydata(v.tolist(),[],t[:,::-1].tolist());me.update();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=add(me,nm,m,loc);sm_=o.modifiers.new('s','SMOOTH');sm_.factor=.5;sm_.iterations=3;out.append(o)
    hs=[]
    for s in(-1,1):
        w=Vector((s*.135,.44,.795));mb=D.metaballs.new('h');mb.resolution=.006;mb.render_resolution=.005
        def e(p,r):q=mb.elements.new();q.co=p;q.radius=r
        for i in range(5):e(w+Vector((-s*.004*i,.013*i,-.001*i)),.05)
        for k in range(4):
            b=w+Vector((s*(.03-.02*k),.055,-.004));
            for i in range(7):e(b+Vector((0,.0105*i,-.00055*i*i)),.0165)
        for i in range(5):e(w+Vector((-s*(.03+.007*i),.012+.01*i,-.006)),.018)
        o=D.objects.new('hand%d'%s,mb);bpy.context.collection.objects.link(o);o.location=loc;mb.materials.append(skin);hs.append(o)
    return out+hs
def phones(loc,m,led):
    x,y,z=loc
    tube([(x+.137*math.cos(a),y+.045,z+1.325+.158*math.sin(a)) for a in np.linspace(-.05,math.pi+.05,40)],.0095,m)
    for s in(-1,1):
        lathe([(0,-.022),(.036,-.022),(.045,-.012),(.045,.012),(.036,.022),(0,.022)],(x+s*.137,y+.05,z+1.305),m,rot=(0,math.pi/2,0));lathe([(.026,0),(.031,.002),(.026,.004)],(x+s*.1605,y+.05,z+1.305),led,rot=(0,math.pi/2,0))
def city(y0,dawn=False,n=130):
    pal=[(1,.62,.28),(1,.78,.5),(.6,.78,1),(1,.5,.2)];ms=[mat('w%d'%i,(0,0,0),1,emit=c,es=(3 if dawn else 16)) for i,c in enumerate(pal)];body=mat('bld',(.02,.026,.04) if not dawn else (.12,.1,.12),.9)
    v=[[],[],[],[]];f=[[],[],[],[]]
    for i in range(n):
        y=y0+random.random()**.8*110;x=random.uniform(-1,1)*(18+.62*y);w=random.uniform(5,11);h=random.uniform(4,17)+y*.10;box((w,6,h),(x,y+3,h/2-16),body,0)
        for a in np.arange(-w/2+.8,w/2-.6,1.5):
            for b in np.arange(1.5,h-1,1.9):
                if random.random()<(.24 if not dawn else .1):
                    k=random.choice([0,0,1,1,2,3]);q=len(v[k]);X=x+a;Zb=b-16;v[k]+=[(X,y-.05,Zb),(X+.8,y-.05,Zb),(X+.8,y-.05,Zb+1),(X,y-.05,Zb+1)];f[k].append((q,q+1,q+2,q+3))
    for k in range(4):me=D.meshes.new('cw');me.from_pydata(v[k],[],f[k]);me.update();add(me,'cw',ms[k])
def depth(path,w,h):
    s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get();c=s.camera;W,H=w//8,h//8;fr=c.data.view_frame(scene=s);tr,br,bl,tl=[Vector(p) for p in fr];M=c.matrix_world;o=M.translation;R=M.to_3x3();fw=R@Vector((0,0,-1));z=np.full((H,W),200.,np.float32)
    for j in range(H):
        for i in range(W):
            p=tl+(tr-tl)*((i+.5)/W)+(bl-tl)*((j+.5)/H);d=(R@p).normalized();hit,q,*_=s.ray_cast(dg,o+d*.05,d)
            if hit:z[j,i]=(q-o).dot(fw)
    np.save(path,z)
def render(path):
    s=bpy.context.scene;s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16';s.render.filepath=path;bpy.ops.render.render(write_still=True)
