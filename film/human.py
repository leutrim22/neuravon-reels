# A realistic person: MakeHuman base mesh (CC0) + own posing, simulated hoodie and strand hair.
import json,numpy as np,math,os
from setb import *
MH=os.environ.get('MH','/home/claude/ext/mh/makehuman/data')
def load(extra=(),female=False):
    V=[];F={};g=None
    for l in open(MH+'/3dobjs/base.obj'):
        p=l.split()
        if not p:continue
        if p[0]=='v':V.append([float(a) for a in p[1:4]])
        elif p[0]=='g':g=p[1]
        elif p[0]=='f':F.setdefault(g,[]).append([int(a.split('/')[0])-1 for a in p[1:]])
    V=np.array(V)
    T=[('macrodetails/caucasian-male-young',1),('macrodetails/universal-male-young-averagemuscle-averageweight',1)]+list(extra)
    if female:T=[('macrodetails/caucasian-female-young',.68),('macrodetails/caucasian-female-old',.32),('macrodetails/universal-female-young-averagemuscle-averageweight',1)]+list(extra)
    for n,w in T:
        for l in open(f'{MH}/targets/{n}.target'):
            if l[0] in '#\n':continue
            a=l.split();V[int(a[0])]+=w*np.array([float(x) for x in a[1:4]])
    return np.stack([-V[:,0],V[:,2],V[:,1]],1)*.1,F
def axis(a,d):
    a=np.array(a,float);a/=np.linalg.norm(a);d=math.radians(d);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+math.sin(d)*K+(1-math.cos(d))*K@K
def between(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);c=np.cross(a,b);s=np.linalg.norm(c);return np.eye(3) if s<1e-8 else axis(c,math.degrees(math.atan2(s,a@b)))
class Rig:
    def __init__(s,V):
        k=json.load(open(MH+'/rigs/default.mhskel'));s.V=V;s.b=k['bones'];s.h={n:V[k['joints'][b['head']]].mean(0) for n,b in s.b.items()};s.t={n:V[k['joints'][b['tail']]].mean(0) for n,b in s.b.items()}
        s.M={n:np.eye(4) for n in s.b};s.ch={}
        for n,b in s.b.items():s.ch.setdefault(b['parent'],[]).append(n)
        s.w=json.load(open(MH+'/rigs/default_weights.mhw'))['weights']
    def p(s,n,tail=False):return (s.M[n]@np.append(s.t[n] if tail else s.h[n],1))[:3]
    def rot(s,n,R):
        c=s.p(n);A=np.eye(4);A[:3,:3]=R;A[:3,3]=c-R@c;q=[n]
        while q:x=q.pop();s.M[x]=A@s.M[x];q+=s.ch.get(x,[])
    def move(s,d):
        A=np.eye(4);A[:3,3]=d
        for n in s.M:s.M[n]=A@s.M[n]
    def ik(s,a,b,c,target,hint):      # a: first bone, b: second bone, c: end bone
        S,E,W=s.p(a),s.p(b),s.p(c);l1,l2=np.linalg.norm(E-S),np.linalg.norm(W-E);D=np.array(target)-S;d=min(np.linalg.norm(D),(l1+l2)*.995);u=D/np.linalg.norm(D);x=(l1*l1-l2*l2+d*d)/(2*d);h=math.sqrt(max(0,l1*l1-x*x));n=np.array(hint)-S;n=n-(n@u)*u;n/=np.linalg.norm(n);e=S+u*x+n*h
        s.rot(a,between(E-S,e-S));E=s.p(b);W=s.p(c);s.rot(b,between(W-E,np.array(target)-E))
    def skin(s):
        n=len(s.V);A=np.zeros((n,4,4));tw=np.zeros(n)
        for b,l in s.w.items():
            if b not in s.M or not l:continue
            i=np.array([x[0] for x in l]);w=np.array([x[1] for x in l]);np.add.at(A,i,w[:,None,None]*s.M[b]);np.add.at(tw,i,w)
        bad=tw<1e-6;A[bad]=s.M['head'];tw[bad]=1;A/=tw[:,None,None];return np.einsum('nij,nj->ni',A[:,:3],np.c_[s.V,np.ones(n)])[:,:3]
def mesh(V,F,name,m,sub=0):
    F=[f[::1] for f in F];ix=sorted({i for f in F for i in f});mp={i:k for k,i in enumerate(ix)};me=D.meshes.new(name);me.from_pydata(V[ix].tolist(),[],[[mp[i] for i in f] for f in F]);me.update();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=add(me,name,m)
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    return o,ix
def normals(V,F):
    N=np.zeros_like(V)
    for f in F:a=np.cross(V[f[1]]-V[f[0]],V[f[-1]]-V[f[0]]);N[f]+=a
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def strands(root,nrm,flow,length,seg,rad,mat_,name,jit=.35,curl=0,seed=1):
    r=np.random.default_rng(seed);n=len(root);P=np.zeros((n,seg,3));P[:,0]=root;d=nrm.copy();ph=r.random(n)*6.28
    for k in range(1,seg):
        u=k/(seg-1);g=nrm*(1-u)*1.0+flow*(.35+1.1*u)+r.normal(size=(n,3))*jit*.12+np.array([0,0,-.35*u]);g+=curl*np.stack([np.sin(ph+u*7),np.cos(ph+u*7),0*ph],1);g/=np.linalg.norm(g,axis=1,keepdims=True);P[:,k]=P[:,k-1]+g*(length/(seg-1))[:,None]
    h=D.hair_curves.new(name);h.add_curves([seg]*n);h.attributes['position'].data.foreach_set('vector',P.reshape(-1).astype(np.float32));a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',(rad*np.tile(np.linspace(1,.25,seg),n)).astype(np.float32));h.materials.append(mat_);o=D.objects.new(name,h);bpy.context.collection.objects.link(o);return o
def hairmat(col,name='hair'):
    m=D.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();h=nt.nodes.new('ShaderNodeBsdfHairPrincipled');h.parametrization='COLOR';h.inputs['Color'].default_value=(*col,1);h.inputs['Roughness'].default_value=.45;h.inputs['Random Roughness'].default_value=.2;o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(h.outputs[0],o.inputs[0]);return m
def scalpdark():pass
def skinmat(col=(.56,.33,.235)):
    m=mat('skin',col,.46);nt=m.node_tree;p=nt.nodes['Principled BSDF'];p.inputs['Subsurface Weight'].default_value=.22;p.inputs['Subsurface Radius'].default_value=(1,.32,.16);p.inputs['Subsurface Scale'].default_value=.006;p.inputs['Specular IOR Level'].default_value=.5;p.inputs['Coat Weight'].default_value=.12;p.inputs['Coat Roughness'].default_value=.28
    co=nt.nodes.new('ShaderNodeTexCoord');a=nt.nodes.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=26;a.inputs['Detail'].default_value=5;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[0].color=(col[0]*.82,col[1]*.68,col[2]*.64,1);r.color_ramp.elements[1].position=.66;r.color_ramp.elements[1].color=(*[min(1,c*1.1) for c in col],1);nt.links.new(co.outputs['Object'],a.inputs['Vector']);nt.links.new(a.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],p.inputs['Base Color'])
    b1=nt.nodes.new('ShaderNodeTexVoronoi');b1.inputs['Scale'].default_value=620;b2=nt.nodes.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.16;b2.inputs['Distance'].default_value=.0006;nt.links.new(co.outputs['Object'],b1.inputs['Vector']);nt.links.new(b1.outputs[0],b2.inputs['Height']);nt.links.new(b2.outputs[0],p.inputs['Normal']);return m
def liptint(body,ix,m,col,n):
    w=np.zeros(n)
    for t in('mouth-lowerlip-volume-incr','mouth-upperlip-volume-incr'):
        for l in open(f'{MH}/targets/mouth/{t}.target'):
            if l[0] in '#\n':continue
            a=l.split();w[int(a[0])]=max(w[int(a[0])],np.linalg.norm([float(x) for x in a[1:4]]))
    w=np.clip(w/w.max()*1.9-.12,0,1)[ix];at=body.data.attributes.new('lip','FLOAT','POINT');at.data.foreach_set('value',w.astype(np.float32))
    nt=m.node_tree;p=nt.nodes['Principled BSDF'];src=p.inputs['Base Color'].links[0].from_socket;a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='lip';x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(*col,1);nt.links.new(a.outputs['Fac'],x.inputs[0]);nt.links.new(src,x.inputs[6]);nt.links.new(x.outputs[2],p.inputs['Base Color'])
def curves(P,rad,mat_,name,tip=.3):
    n,seg=P.shape[:2];h=D.hair_curves.new(name);h.add_curves([seg]*n);h.attributes['position'].data.foreach_set('vector',P.reshape(-1).astype(np.float32));a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',(rad*np.tile(np.linspace(1,tip,seg),n)).astype(np.float32));h.materials.append(mat_);o=D.objects.new(name,h);bpy.context.collection.objects.link(o);return o
def bunhair(h,hc,ey_,ez,toW,hm):
    # every strand is combed over the skull into a bun at the back
    from scipy.spatial import cKDTree
    r=np.random.default_rng(31);d=h-hc;R0=np.linalg.norm(d,axis=1);d0=d/R0[:,None];kd=cKDTree(d0);b=np.array([0,-1.,-.12]);b/=np.linalg.norm(b);n=len(h);S=22;nrm=lambda q:q/np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-9)
    # parted a little off centre: the front falls to the sides, over the top of the ear, then back
    sg=np.where(h[:,0]>.009+.0012*np.sin(h[:,1]*90)+r.normal(size=n)*.0013,1.,-1.);front=np.clip((d0[:,1]+.45)/.95,0,1)*np.clip((d0[:,2]+.25)/.5,0,1);lock=np.sin(d0[:,1]*31+2*np.sin(d0[:,2]*11))*.5+.5*np.sin(d0[:,1]*67-d0[:,2]*29);W=nrm(np.stack([sg*.95,-.02+.10*lock-.25*(1-d0[:,2]),-.16+.045*r.normal(size=n)+.30*np.clip(.35-d0[:,1],0,1)],1));mid=nrm(d0+b+np.stack([sg*.25,0*sg,0*sg],1));w=nrm(front[:,None]*W+(1-front)[:,None]*mid);tb=nrm(b+r.normal(size=(n,3))*.055);lay_=r.random(n)**1.5;P=np.zeros((n,S,3))
    for k in range(S):
        u=k/(S-1);q=nrm((1-u)**2*d0+1.7*u*(1-u)*w+u*u*tb);di,ii=kd.query(q,k=12);rr=R0[ii].mean(1);lift=min(1,k/4.)*(.002+.0075*lay_+.0022*lock)+.0025*front*np.sin(np.pi*min(1,u*1.3))*(k>0);P[:,k]=hc+q*((rr if k else R0)+lift)[:,None]
    curves(toW(P.reshape(-1,3)).reshape(P.shape),.00008,hm,'hair',.8)
    di,ii=kd.query(b,k=20);c=hc+b*(R0[ii].mean()+.018);e1=np.array([1.,0,0]);e2=np.cross(b,e1);m=15000;S=26;P=np.zeros((m,S,3));a0=r.random(m)*6.28;ph=r.random(m)*6.28;mi=.0185*np.sqrt(r.random(m)*.45+.55);le=1.8+2.2*r.random(m);tw=.8+.5*r.random(m)
    for k in range(S):
        u=k/(S-1);a=a0+le*u;f=ph+tw*u*2.2+.25*np.sin(a*3);rad=.0205+mi*np.cos(f);P[:,k]=c+(np.cos(a)*rad)[:,None]*e1+(np.sin(a)*rad)[:,None]*e2+(mi*1.05*np.sin(f)+.002*np.sin(a*5+ph))[:,None]*b
    curves(toW(P.reshape(-1,3)).reshape(P.shape),.00009,hm,'bun',.8)
    # loose strands at the temples and a little fuzz
    y=h[:,1]-ey_;z=h[:,2]-ez;t=np.where((np.abs(h[:,0])>.056)&(y>-.062)&(y<-.028)&(z<.055)&(z>.0))[0];t=t[r.permutation(len(t))[:150]] if len(t) else t
    if len(t):
        S=16;P=np.zeros((len(t),S,3));P[:,0]=h[t];sx=np.sign(h[t,0]);L=.060+.045*r.random(len(t));g=r.integers(0,4,len(t))
        for k in range(1,S):
            u=k/(S-1);s_=np.stack([sx*(.55*(1-u)**2-.10*u+.10*np.sin(u*5+g)),.42*(1-u)-.10+.14*np.sin(u*4+g*1.7),-1.*np.ones(len(t))],1)+r.normal(size=(len(t),3))*.05;s_/=np.linalg.norm(s_,axis=1,keepdims=True);P[:,k]=P[:,k-1]+s_*(L/(S-1))[:,None]
        curves(toW(P.reshape(-1,3)).reshape(P.shape),.00007,hm,'wisps',.3)
def curls(q,nn,hc,hd,length,hm,clumps=1500):
    # short curly hair: strands share the spiral of the lock they belong to
    from scipy.spatial import cKDTree
    r=np.random.default_rng(41);n=len(q);ci=r.choice(n,clumps,replace=False);kd=cKDTree(q[ci]);k_=kd.query(q)[1];S=26;c0=(hd@np.append(hc,1))[:3]
    A=np.zeros((clumps,S,3));A[:,0]=q[ci];d=nn[ci]*.75+r.normal(size=(clumps,3))*.38;L=length*(.65+.6*r.random(clumps))
    for k in range(1,S):
        u=k/(S-1);g=d+np.array([0,0,-1.15*u]);g/=np.linalg.norm(g,axis=1,keepdims=True);A[:,k]=A[:,k-1]+g*(L/(S-1))[:,None];v=A[:,k]-c0;R_=np.linalg.norm(v,axis=1);A[:,k]=c0+v*np.maximum(1,(np.linalg.norm(q[ci]-c0,axis=1)+.004*min(1,k/4))/R_)[:,None]
    T=np.gradient(A,axis=1);T/=np.maximum(np.linalg.norm(T,axis=2,keepdims=True),1e-9);e1=np.cross(T,np.array([.31,.2,.93]));e1/=np.maximum(np.linalg.norm(e1,axis=2,keepdims=True),1e-9);e2=np.cross(T,e1)
    ph=r.random(clumps)*6.28;tn=(2.6+1.6*r.random(clumps))*r.choice((-1,1),clumps);ra=.0036+.0030*r.random(clumps);off=q-q[ci][k_];ps=r.normal(size=n)*.38;rs=1+r.normal(size=n)*.22;P=np.zeros((n,S,3))
    for k in range(S):
        u=k/(S-1);a=ph[k_]+ps+tn[k_]*6.28*u;w=(ra[k_]*rs*min(1,u*4))[:,None];P[:,k]=A[k_,k]+off*(1-.72*min(1,u*1.6))+(np.cos(a)[:,None]*e1[k_,k]+np.sin(a)[:,None]*e2[k_,k])*w
    curves(P,.00009,hm,'curls',.7)
def lashes(P,F,hm):
    r=np.random.default_rng(8)
    for s in 'lr':
        c=P[sorted({i for f in F[f'helper-{s}-eye'] for i in f})].mean(0)
        for nm,L,den in(('2',.80,8),('1',.30,2)):
            C=[]
            for f in F[f'helper-{s}-eyelashes-{nm}']:
                q=P[f];o=np.argsort(np.linalg.norm(q-c,axis=1));ro,ti=q[o[:2]],q[o[2:]]
                if (ro[1]-ro[0])@(ti[1]-ti[0])<0:ti=ti[::-1]
                if np.linalg.norm(ti.mean(0)-c)-np.linalg.norm(ro.mean(0)-c)<.0008:continue
                for _ in range(den):u=r.random();a=ro[0]*(1-u)+ro[1]*u;b=ti[0]*(1-u)+ti[1]*u;b=a+(b-a)*L*(.75+.35*r.random())+r.normal(size=3)*.0004;C.append([a+(b-a)*k/5+np.array([0,0,(.0011 if nm=='2' else -.0004)*(k/5)**2]) for k in range(6)])
            if C:curves(np.array(C),.00009,hm,'lash'+s+nm,.2)
def fabric(col,name='fab'):
    m=mat(name,col,.93,sheen=.35);nt=m.node_tree;p=nt.nodes['Principled BSDF'];p.inputs['Sheen Roughness'].default_value=.5;co=nt.nodes.new('ShaderNodeTexCoord');w=nt.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=1500;w.inputs['Detail'].default_value=2;n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=300;mx=nt.nodes.new('ShaderNodeValToRGB');mx.color_ramp.elements[0].position=.3;mx.color_ramp.elements[0].color=(*[c*.72 for c in col],1);mx.color_ramp.elements[1].position=.7;mx.color_ramp.elements[1].color=(*[c*1.25 for c in col],1);b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.35;b.inputs['Distance'].default_value=.0012
    for x in(w,n):nt.links.new(co.outputs['Object'],x.inputs['Vector'])
    nt.links.new(n.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[0],p.inputs['Base Color']);nt.links.new(w.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal']);return m
GRIP=dict(wx=.070,wu=-.134,wn=-.047,fu=.85,fx=.52,fn=-.02,roll=.12,c1=0,c2=5,c3=4,tx=.040,tu=-.050)
def person(seat=(0,-.40,.475),hands=((-.10,.045,.822),(.10,.045,.822)),look=(0,.6,1.14),lean=6,hood=(.05,.056,.068),hair=(.022,.013,.008),skin=(.50,.262,.165),targets=(),beard=True,cloth=True,phones_=True,phm=None,led=None,cache=None,hooded=True,specs=None,female=False,updo=False,lips=None,gold=None,grip=None,beanie=None,point=None,stand=False,beardlen=None,curly=None,hairlen=1.):
    V,F=load(targets,female);R=Rig(V);hip=(R.p('upperleg01.L')+R.p('upperleg01.R'))/2;R.move(np.array(seat)+np.array([0,0,.085])-hip)
    X=(1,0,0)
    for s in ('' if stand else 'LR'):R.rot(f'upperleg01.{s}',axis((0,0,1),(7 if s=='L' else -7))@axis(X,86));R.rot(f'lowerleg01.{s}',axis(X,-84))
    if stand==2:      # feet under the hips
        for s_,q in(('L',-6.5),('R',6.5)):R.rot(f'upperleg01.{s_}',axis((0,1,0),q));R.rot(f'foot.{s_}',axis((0,1,0),-q))
    for b,d in(('spine05',-lean*.35),('spine04',-lean*.35),('spine03',-lean*.5),('spine02',-lean*.55),('spine01',-lean*.3)):R.rot(b,axis(X,d))
    R.rot('neck01',axis(X,-7));R.rot('neck02',axis(X,-3))
    e=R.p('head')+np.array([0,.09,.06]);d=np.array(look)-e;R.rot('head',axis((0,0,1),math.degrees(math.atan2(-d[0],d[1]))));f=math.degrees(math.atan2(d[2],math.hypot(d[0],d[1])));tilt=lean*2.05+10+f;R.rot('head',axis(X,tilt*.9))
    if grip:      # both hands round a phone: grip=(centre, up, normal towards the face)
        C,gu,gn=[np.array(q,float) for q in grip];gu/=np.linalg.norm(gu);gn/=np.linalg.norm(gn);gx_=np.cross(gu,gn);nrm=lambda v:v/np.linalg.norm(v)
        for s in 'LR':
            sg=-1 if s=='L' else 1;R.rot(f'clavicle.{s}',axis((0,0,1),-sg*4));S=R.p(f'upperarm01.{s}');wr_=C+gx_*sg*GRIP['wx']+gu*GRIP['wu']+gn*GRIP['wn'];R.ik(f'upperarm01.{s}',f'lowerarm01.{s}',f'wrist.{s}',wr_,S+np.array([sg*.22,-.05,-.5]))
            f_=nrm(gu*GRIP['fu']-gx_*sg*GRIP['fx']+gn*GRIP['fn']);R.rot(f'wrist.{s}',between(R.p(f'finger3-1.{s}')-R.p(f'wrist.{s}'),f_));a=R.p(f'finger2-1.{s}')-R.p(f'finger5-1.{s}');a=a-(a@f_)*f_;w2=gx_*sg+gn*GRIP['roll'];w2=w2-(w2@f_)*f_;ph_=math.degrees(math.atan2(np.cross(a,w2)@f_,a@w2))      # the forearm shares the twist
            for b_ in('lowerarm01','lowerarm02'):fa=nrm(R.p(f'wrist.{s}')-R.p(f'lowerarm01.{s}'));R.rot(f'{b_}.{s}',axis(fa,ph_*.36))
            R.rot(f'wrist.{s}',between(R.p(f'finger3-1.{s}')-R.p(f'wrist.{s}'),f_));a=R.p(f'finger2-1.{s}')-R.p(f'finger5-1.{s}');a=a-(a@f_)*f_;R.rot(f'wrist.{s}',between(a,w2));w2=nrm(w2);palm=np.cross(f_,w2)*(1 if s=='L' else -1);cx_=np.cross(f_,palm)
            for k in(2,3,4,5):
                b_=nrm(R.p(f'finger{k}-2.{s}')-R.p(f'finger{k}-1.{s}'));R.rot(f'finger{k}-1.{s}',between(b_,nrm(b_*.35+f_*.65+w2*(3.2-k)*.05)))      # fingers side by side
                for j,g in((1,GRIP['c1']),(2,GRIP['c2']),(3,GRIP['c3'])):R.rot(f'finger{k}-{j}.{s}',axis(cx_,g+(k-3)*2.5))
            j3=C+gx_*sg*GRIP['tx']+gu*GRIP['tu']+gn*.020;tip=C+gx_*sg*(GRIP['tx']-.022)+gu*(GRIP['tu']+.020)+gn*.0125;R.ik(f'finger1-1.{s}',f'finger1-2.{s}',f'finger1-3.{s}',j3,C+gx_*sg*.14+gn*.05-gu*.03);R.rot(f'finger1-3.{s}',between(R.p(f'finger1-3.{s}',True)-R.p(f'finger1-3.{s}'),tip-R.p(f'finger1-3.{s}')))
        hands=()
    M0={k:v.copy() for k,v in R.M.items()};hands=list(hands)
    for it_ in range(4 if point else 1):
        if it_:R.M={k:v.copy() for k,v in M0.items()}
        for s,h in zip('LR',hands):
            sg=-1 if s=='L' else 1;R.rot(f'clavicle.{s}',axis((0,0,1),-sg*7)@axis((0,1,0),sg*5));S=R.p(f'upperarm01.{s}');R.ik(f'upperarm01.{s}',f'lowerarm01.{s}',f'wrist.{s}',h,S+np.array([sg*.30,-.02,-.5]))
            w=R.p(f'wrist.{s}');m=R.p(f'finger3-1.{s}');R.rot(f'wrist.{s}',between(m-w,np.array([-.20,1,-.30]) if point and s=='R' else np.array([-sg*.10,1,-.07])));a=R.p(f'finger2-1.{s}')-R.p(f'finger5-1.{s}');fw=R.p(f'finger3-1.{s}')-R.p(f'wrist.{s}');fw/=np.linalg.norm(fw);a=a-(a@fw)*fw;w2=np.array([-sg,0,.10]);w2=w2-(w2@fw)*fw;R.rot(f'wrist.{s}',between(a,w2))
            rr=np.random.default_rng(3 if s=='L' else 9)
            if point and s=='R':
                for k,c in((2,(3,-9,-6)),(3,(-46,-58,-34)),(4,(-52,-62,-36)),(5,(-54,-60,-36))):
                    for j in(1,2,3):R.rot(f'finger{k}-{j}.R',axis(X,c[j-1]))
                for j,g,u_ in((1,-16,-8),(2,-24,0),(3,-22,0)):R.rot(f'finger1-{j}.R',axis((0,0,1),g)@axis((1,0,0),u_))
                break
            for k in(2,3,4,5):
                for j,g in((1,-9),(2,-27),(3,-15)):R.rot(f'finger{k}-{j}.{s}',axis(X,g+rr.uniform(-6,6)+(9 if (k,s) in((2,'R'),(4,'L')) and j==1 else 0)))
            R.rot(f'finger1-2.{s}',axis((0,0,1),sg*14))
        if point:
            tp_=R.p('finger2-3.R',True);hands[1]=np.array(hands[1])+np.array(point[0])-tp_
    if point:
        print('tip',tp_,'wrist',R.p('wrist.R'));w_=axis((1,0,0),point[1]*.75);R.rot('wrist.R',w_);R.rot('finger2-1.R',axis((1,0,0),point[1]*.5))
    P=R.skin();sk=skinmat(skin);bodyF=[f for f in F['body']];bix=np.array(sorted({i for f in F['body'] for i in f}));N=normals(P,bodyF);body,ix=mesh(P,bodyF,'body',sk,2);lips and liptint(body,ix,sk,lips,len(V))
    hd=R.M['head'];H=lambda q:(np.linalg.inv(hd)@np.c_[q,np.ones(len(q))].T).T[:,:3]    # back to the unposed head
    top=V[[i for f in F['body'] for i in f]][:,2].max();rest=V
    # eyes
    for s in 'lr':
        g=[f for f in F.get(f'helper-{s}-eye',[])]
        if g:
            c=P[sorted({i for f in g for i in f})].mean(0);lathe([(0,.0)]+[(.0122*math.sin(a),.0122-.0122*math.cos(a)) for a in np.linspace(.05,3.1,20)],(0,0,0),None).location=(0,0,-9);sp=D.meshes.new('eye');n_=40;vs=[];fs=[]
            dr=np.array(look)-c;dr/=np.linalg.norm(dr);rr=.01235;bpy.context.scene['eye_'+s]=[float(a) for a in c]
            for a in np.linspace(0,math.pi,n_):
                for b in np.linspace(0,2*math.pi,n_,endpoint=False):vs.append((rr*math.sin(a)*math.cos(b),rr*math.sin(a)*math.sin(b),rr*math.cos(a)))
            fs=[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(n_-1) for j in range(n_)];sp.from_pydata(vs,[],fs);sp.update();col=sp.attributes.new('c','FLOAT_COLOR','POINT');q=[]
            for v in vs:a=math.acos(max(-1,min(1,v[2]/rr)));q+=([.002,.002,.002,1] if a<.2 else [.10,.045,.018,1] if a<.47 else [.03,.015,.01,1] if a<.53 else [.34,.29,.27,1])
            col.data.foreach_set('color',q);sp.polygons.foreach_set('use_smooth',[True]*len(fs));em=mat('eye'+s,(1,1,1),.04);at=em.node_tree.nodes.new('ShaderNodeAttribute');at.attribute_name='c';em.node_tree.links.new(at.outputs['Color'],em.node_tree.nodes['Principled BSDF'].inputs['Base Color']);o=add(sp,'eye',em,tuple(c));o.rotation_euler=Vector(dr).to_track_quat('Z','Y').to_euler()
    # hair, brows, stubble: roots scattered over head triangles
    rng=np.random.default_rng(11);tri=[]
    hw={x[0] for b in('head',) for x in R.w[b]}
    for f in bodyF:
        if all(i in hw for i in f):tri.append((f[0],f[1],f[2]));tri.append((f[0],f[2],f[-1]))
    tri=np.array(tri);A=np.linalg.norm(np.cross(P[tri[:,1]]-P[tri[:,0]],P[tri[:,2]]-P[tri[:,0]]),axis=1)
    def scatter(n,ok,seed):
        r=np.random.default_rng(seed);t=tri[r.choice(len(tri),n,p=A/A.sum())];u=np.sqrt(r.random(n));v=r.random(n);w=np.stack([1-u,u*(1-v),u*v],1)[...,None];q=(P[t]*w).sum(1);nn=(N[t]*w).sum(1);nn/=np.linalg.norm(nn,axis=1,keepdims=True);h=(rest[t]*w).sum(1);m=ok(h,r);return q[m],nn[m],h[m]
    ey=rest[sorted({i for f in F['helper-l-eye'] for i in f})].mean(0);ez,ey_=ey[2],ey[1];hc=np.array([0,ey_-.085,ez+.03])
    def scalp(h,r):
        y=h[:,1]-ey_;z=h[:,2]-ez;x=np.abs(h[:,0])
        if updo or curly:
            line=np.interp(-y,[-.05,.010,.030,.050,.064,.078,.110,.120,.150],[.064,.062,.050,.028,.006,.022,.020,-.030,-.066])+.004*np.cos(x*70)-.004+.0015*np.sin(x*400);ear=(np.abs(y+.092)<.024)&(z<.020)&(z>-.06)&(x>.066);return (z>line-np.abs(r.normal(size=len(h)))*.0035*(r.random(len(h))<.5))&~ear
        line=np.where(y>-.03,.066-.35*x+.012*np.cos(h[:,0]*60),np.where(y>-.075,.066-(-.03-y)*1.05,.018-(-.075-y)*1.5));ear=(np.abs(y+.092)<.026)&(z<.022)&(z>-.06)&(x>.066);return (z>np.maximum(line,-.075)+r.normal(size=len(h))*(.0035 if hairlen==1 else .0085))&~ear
    q,nn,h=scatter(420000,scalp,5);z=h[:,2]-ez;y=h[:,1]-ey_;up=np.clip((z-.045)/.06,0,1);L=.012+.027*up**1.2+.007*np.random.default_rng(2).random(len(q));Hm=hd[:3,:3]
    fl=np.stack([np.sign(h[:,0])*.25*(1-up)+.35*up,.55*up-.25*(1-up)-.2,-.9*(1-up)+.15*up],1);cl=np.sin(h[:,0]*95+3*np.sin(h[:,1]*70))*.35;fl[:,0]+=cl*up;fl[:,1]+=np.cos(h[:,1]*88+h[:,0]*50)*.3*up;fl=fl@Hm.T
    hm=hairmat(hair);L=L*hairlen
    if beanie:
        bl=lambda y_:.050+y_*.30      # brim height over the eyes, falling to the back of the head
        kp=z<bl(y)+.004;q,nn,fl,L=q[kp],nn[kp],fl[kp],L[kp]*.55
        from scipy.spatial import cKDTree
        hv=rest[sorted(hw&set(bix.tolist()))];hv=hv[(hv[:,2]>ez-.05)&(np.abs(hv[:,0])<.0775)];dv=hv-hc;rv=np.linalg.norm(dv,axis=1);kd=cKDTree(dv/rv[:,None]);NA,NV=360,56;G=np.zeros((NV,NA,3));az=np.linspace(0,2*math.pi,NA,endpoint=False);tv=np.linspace(0,1,NV);rr0=np.zeros((NV,NA))
        for i_ in range(NA):
            cs,sn=math.cos(az[i_]),math.sin(az[i_]);e0=0.
            for _ in range(12):
                d_=np.array([cs*math.cos(e0),sn*math.cos(e0),math.sin(e0)]);rh_=rv[kd.query(d_,k=6)[1]].mean();pz_=hc+d_*rh_;e0+=(ez+bl(pz_[1]-ey_)-pz_[2])/rh_*.7
            e_=e0+(math.pi/2-e0)*tv;G[:,i_]=np.stack([cs*np.cos(e_),sn*np.cos(e_),np.sin(e_)],1)
        rr0=rv[kd.query(G.reshape(-1,3),k=9)[1]].mean(1).reshape(NV,NA)
        for _ in range(5):rr0=(np.roll(rr0,3,1)+np.roll(rr0,-3,1)+rr0*2)/4
        cuff=np.clip((.30-tv)/.03,0,1)*np.clip(tv/.02,0.4,1);rib=np.cos(az*64);top_=np.clip((tv-.3)/.7,0,1)
        off_=.0065+.0065*cuff[:,None]+(.0016*cuff+.0011*(1-cuff)*np.clip((1-tv)*3,0,1))[:,None]*rib[None]+(.020*np.sin(top_*math.pi*.5)**1.6)[:,None]+.0035*np.sin(az*3+1)[None]*np.sin(top_*math.pi)[:,None]
        W_=hc+G*(rr0+off_)[...,None];W_[...,1]-=.012*top_[:,None]**1.5;W_=(hd@np.c_[W_.reshape(-1,3),np.ones(NV*NA)].T).T[:,:3];fs=[(i_*NA+j,i_*NA+(j+1)%NA,(i_+1)*NA+(j+1)%NA,(i_+1)*NA+j) for i_ in range(NV-1) for j in range(NA)];me=D.meshes.new('beanie');me.from_pydata(W_.tolist(),[],fs);me.update();me.polygons.foreach_set('use_smooth',[True]*len(fs));o=add(me,'beanie',fabric(beanie,'knit'));so=o.modifiers.new('so','SOLIDIFY');so.thickness=.006;so.offset=-1
    if updo:
        bunhair(h,hc,ey_,ez,lambda q:(hd@np.c_[q,np.ones(len(q))].T).T[:,:3],hm);lashes(P,F,mat('lash',(.006,.004,.003),.6))
    elif curly:curls(q,nn,hc,hd,curly,hm);lashes(P,F,mat('lash',(.006,.004,.003),.6))
    else:len(q) and strands(q,nn,fl,L,7,.00008,hm,'hair',jit=.8,curl=.12)
    if gold:      # small hoops
        for sx in(-1,1):
            e=rest[bix];k=e[np.argmin(np.linalg.norm(e-np.array([sx*.075,ey_-.080,ez-.040]),axis=1))];a=(hd@np.append(k,1))[:3];tube([tuple(a+np.array([sx*.0018,.0072*math.sin(t),-.0062-.0072*math.cos(t+math.pi)])) for t in np.linspace(0,2*math.pi,33)],.00085,gold)
    def brow(h,r):
        # soft edges
        x=np.abs(h[:,0]);y=h[:,1]-ey_;z=h[:,2]-ez;c=.0195+(.0042 if updo or curly else .006)*np.sin((x-.012)/.045*2.6);return (x>.012)&(x<(.052 if hairlen==1 else .043))&(np.abs(z-c)<(.0030 if updo or curly else .0042)*np.clip((.058-x)/.03,.3,1))&(y>-.03)
    q,nn,h=scatter(240000,brow,6);fl=np.stack([np.sign(h[:,0]),0*z[:1].repeat(len(h)),.35+0*h[:,0]],1)@Hm.T;strands(q,nn,fl,np.full(len(q),.0060 if updo or curly else .0075),4,.00007 if updo or curly else .00009,mat('brow',(.030,.014,.008) if max(hair)<.2 else tuple(c*.42 for c in hair),.6) if updo or curly else hairmat(tuple(c*.45 for c in hair),'brow') if beardlen else hm,'brow',jit=.35 if updo or curly else .8)
    if beard:
        def bd(h,r):
            x=np.abs(h[:,0]);y=h[:,1]-ey_;z=h[:,2]-ez;lip=(np.abs(z+.066)<.011)&(x<.026)&(y>-.01);jaw=(z<-.056+.35*np.clip(-.02-y,0,.09))&(z>-.128)&(y>-.095);mo=(z<-.046)&(z>-.058)&(x<.03);return (jaw|mo)&~lip&(r.random(len(h))<.85)
        if beardlen:      # a full beard: longer towards the chin, combed down, a moustache over the lip
            def bd(h,r):
                x=np.abs(h[:,0]);y=h[:,1]-ey_;z=h[:,2]-ez;lip=(np.abs(z+.068)<.0085)&(x<.024)&(y>-.012);line=-.050+.62*np.clip(-.012-y,0,.09)+.010*np.clip((x-.03)/.03,0,1);jaw=(z<line+r.normal(size=len(h))*.0025)&(z>-.135)&(y>-.090);mo=(z<-.0435)&(z>-.060)&(x<.034);return (jaw|mo)&~lip&(r.random(len(h))<.97)
            q,nn,h=scatter(300000,bd,7);z=h[:,2]-ez;r_=np.random.default_rng(4);mo=(z>-.060)&(np.abs(h[:,0])<.034);ch=np.clip((-.058-z)/.05,0,1)*np.clip(1-np.abs(h[:,0])/.075,.25,1);L_=np.where(mo,.0095,.007+beardlen*ch)*(.7+.5*r_.random(len(h)));fl=np.stack([np.where(mo,np.sign(h[:,0])*.95,-h[:,0]*5.),.12+0*z,np.where(mo,-.55,-.95)],1)@Hm.T;strands(q,nn,fl,L_,8,.000075,hm,'beard',jit=1.1,curl=.22)
        else:
         q,nn,h=scatter(120000,bd,7);strands(q,nn,np.array([[0,.1,-.8]]).repeat(len(q),0),np.full(len(q),.0036),3,.00005,hm,'beard',jit=1.4)
    fb=fabric(hood);dk=fabric([c*.6 for c in hood],'rib')
    # hoodie: the body-suit helper, blown out a little, then dropped as real cloth
    nk=R.p('neck01');tg=F['helper-tights'];TN=normals(P,tg);wr={s:(R.p(f'lowerarm02.{s}',True),R.p(f'lowerarm01.{s}')) for s in 'LR'};rh=R.h;hipz=rh['upperleg01.L'][2]
    def keep(i):
        v=rest[i];return v[2]>hipz-.03 and v[2]<rh['neck01'][2]+(.004 if grip else .028) and (abs(v[0])<abs(rh['lowerarm02.L'][0])*.0+abs(R.t['lowerarm02.L'][0])-.004)
    gf=[f for f in tg if all(keep(i) for i in f)];off=.011 if female else .017;Q=P+TN*off;gm,gi=mesh(Q,gf,'hoodie',fb)
    gx=rest[gi];pin=gm.vertex_groups.new(name='pin');wl=abs(R.t['lowerarm02.L'][0])
    for k,v in enumerate(gx):
        a=max(1 if v[2]>rh['neck01'][2]-.0 and abs(v[0])<.09 else 0,1 if abs(v[0])>wl-.028 else 0,1 if v[2]<hipz-.005 else 0)
        if a:pin.add([k],a,'REPLACE')
    cf=f'{os.path.dirname(os.path.abspath(__file__))}/cloth_{cache}.npz' if cache else None
    if cf and os.path.exists(cf):
        z=np.load(cf);me=D.meshes.new('hoodie');me.from_pydata(z['v'].tolist(),[],z['f'].tolist());me.update();gm.data=me;me.materials.append(fb)
    elif cloth:
        s=gm.modifiers.new('sub','SUBSURF');s.levels=s.render_levels=2;c=gm.modifiers.new('cloth','CLOTH');cs=c.settings;cs.quality=5;cs.mass=.5;cs.tension_stiffness=20;cs.compression_stiffness=12;cs.shear_stiffness=7;cs.bending_stiffness=6;cs.vertex_group_mass='pin';cs.pin_stiffness=1;cs.shrink_min=-.05 if female else -.075;cs.air_damping=3;c.collision_settings.use_collision=True;c.collision_settings.distance_min=.004;c.collision_settings.use_self_collision=False;c.collision_settings.self_distance_min=.004;c.collision_settings.collision_quality=3
        co=body.modifiers.new('col','COLLISION');body.collision.thickness_outer=.006;sc=bpy.context.scene;c.point_cache.frame_start=1;c.point_cache.frame_end=26
        for i in range(1,27):sc.frame_set(i);bpy.context.view_layer.update()
        dg=bpy.context.evaluated_depsgraph_get();me=D.meshes.new_from_object(gm.evaluated_get(dg));gm.modifiers.clear();gm.data=me;body.modifiers.remove(co)
        if cf:np.savez_compressed(cf,v=np.array([v.co[:] for v in me.vertices],np.float32),f=np.array([list(p.vertices) for p in me.polygons],np.int32))
    if grip:      # no loose tongue of cloth under the chin, the hood closes the collar
        import bmesh;bm=bmesh.new();bm.from_mesh(gm.data);c0=R.p('neck01');bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>c0[2]-.026 and v.co.y>c0[1]-.01 and math.hypot(v.co.x-c0[0],v.co.y-c0[1])<.115],context='VERTS');bm.to_mesh(gm.data);bm.free()
    sm=gm.modifiers.new('sm','SMOOTH');sm.factor=.4;sm.iterations=2;so=gm.modifiers.new('so','SOLIDIFY');so.thickness=.004;ss_=gm.modifiers.new('s2','SUBSURF');ss_.levels=ss_.render_levels=1;gm.data.polygons.foreach_set('use_smooth',[True]*len(gm.data.polygons))
    if not gm.data.materials:gm.data.materials.append(fb)
    for s in 'LR':       # ribbed cuffs
        a=R.p(f'lowerarm02.{s}');b=R.p(f'wrist.{s}');d=(b-a)/np.linalg.norm(b-a);c=b-d*.02;o=lathe([(.034,-.03),(.0375,-.026),(.0365,0),(.037,.022),(.034,.028),(.030,.026)],tuple(c),dk,n=72);o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
        for v in o.data.vertices:g=1+.022*math.cos(36*math.atan2(v.co.y,v.co.x));v.co.x*=g;v.co.y*=g
    # hood lying on the back and shoulders
    if hooded:
        st=.0055;cx,cy,cz=R.p('neck01')+np.array([0,.004,.012])+(np.array([0,-.004,-.008]) if grip else 0);X_,Y_,Z_=np.meshgrid(np.arange(-.2,.2,st),np.arange(-.24,.17,st),np.arange(-.17,.13,st),indexing='ij')
        th=np.arctan2(X_,-Y_);back=.5+.5*np.cos(th);rr_=.083+.020*back;zc=.012+.022*back-.052*(1-back)**1.5;tub=.021+.017*back;rad=np.sqrt((X_/1.06)**2+(Y_+.012)**2);col=np.sqrt((rad-rr_)**2+((Z_-zc)/1.45)**2)-tub
        pz=-.045;pc=np.sqrt((X_/.118)**2+((Y_+.118+.35*(Z_-pz)*.4)/.047)**2+((Z_-pz)/.095)**2);pouch=(pc-1)*.047;k=.03;hh=np.clip(.5+.5*(pouch-col)/k,0,1);sd=pouch*(1-hh)+col*hh-k*hh*(1-hh)
        sd+=.0013*np.sin(7*th+26*Z_)*back+.0036*np.sin(52*(Z_+.5*np.abs(X_))+2.5*np.sin(22*X_))*(Y_<-.05)+.003*np.sin(38*X_+60*Z_)*back-.0065*np.exp(-((rad-rr_-.004)/.006)**2)*(Z_>zc)
        v,t,_,_=marching_cubes(sd,0,spacing=(st,)*3);v+=np.array([-.2,-.24,-.17])+np.array([cx,cy,cz]);me=D.meshes.new('hoodd');me.from_pydata(v.tolist(),[],t[:,::-1].tolist());me.update();me.polygons.foreach_set('use_smooth',[True]*len(t));o=add(me,'hoodd',fb);z_=o.modifiers.new('s','SMOOTH');z_.factor=.5;z_.iterations=2
    if not hooded:      # crew neck: a ribbed band where the hood would be
        lo=[k for k,v in enumerate(gm.data.vertices)];vv=np.array([v.co[:] for v in gm.data.vertices]);c0=R.p('neck01');e_=vv[(vv[:,2]>c0[2]-.06)&(np.hypot(vv[:,0]-c0[0],vv[:,1]-c0[1])<.13)]
        an=np.linspace(0,2*math.pi,73);pts=[]
        for q in an[:-1]:
            d_=np.array([math.cos(q),math.sin(q)]);r2=e_[:,:2]-c0[:2];al=(r2@d_)/np.maximum(np.linalg.norm(r2,axis=1),1e-6);n_=e_[al>.985]
            pts.append(n_[np.argmax(n_[:,2])] if len(n_) else np.r_[c0[:2]+d_*.065,c0[2]+.01])
        pts=np.array(pts)
        for _ in range(6):pts=(np.roll(pts,1,0)+pts*2+np.roll(pts,-1,0))/4
        for dz,ro in((0,.0075),(-.009,.0075)):
            q=pts.copy();q[:,2]+=dz;q[:,:2]+=(q[:,:2]-c0[:2])*(-dz*3.2);tube([tuple(x) for x in np.r_[q,q[:2]]],ro,dk)
    if specs:           # thin glasses
        el=np.array(bpy.context.scene['eye_l']);er=np.array(bpy.context.scene['eye_r']);ux=(er-el)/np.linalg.norm(er-el);fw=Hm@np.array([0,1.,0]);uz=np.cross(ux,fw);uz=uz if uz@(Hm@np.array([0,0,1.]))>0 else -uz
        rm=[]
        for c_,sx in((el,-1),(er,1)):
            o_=c_+fw*.0265-uz*.002+ux*sx*.0015;tube([tuple(o_+ux*.0235*math.copysign(abs(math.cos(a))**.8,math.cos(a))+uz*.0195*math.copysign(abs(math.sin(a))**.8,math.sin(a))) for a in np.linspace(0,2*math.pi,49)],.0011,specs);rm.append(o_)
            t0=o_+ux*sx*.0235+uz*.006;ear=c_-fw*.088+ux*sx*.0545+uz*.008;tube([tuple(t0),tuple(t0+ux*sx*.013-fw*.006),tuple(c_-fw*.035+ux*sx*.0475+uz*.007),tuple(ear),tuple(ear-fw*.02-uz*.02)],.0013,specs)
        tube([tuple(rm[0]+ux*.0235+uz*.004),tuple((rm[0]+rm[1])/2+uz*.007+fw*.002),tuple(rm[1]-ux*.0235+uz*.004)],.0011,specs)
    if phones_:
        ea=[P[np.argmin(np.linalg.norm(rest-np.array([sx*.078,ey_-.088,ez-.012]),axis=1))] for sx in(-1,1)];c=(ea[0]+ea[1])/2;ux=(ea[1]-ea[0]);hw_=np.linalg.norm(ux)/2+.012;ux/=np.linalg.norm(ux);uz=Hm@np.array([0,0,1.]);tp=(top-ez+.012)+.012
        tube([tuple(c+ux*hw_*1.0*math.cos(a)+uz*tp*math.sin(a)) for a in np.linspace(.02,math.pi-.02,48)],.0085,phm)
        for sx in(-1,1):
            q=Vector(ux*sx).to_track_quat('Z','Y').to_euler();lathe([(0,-.012),(.030,-.014),(.038,-.006),(.039,.008),(.034,.017),(.02,.0195),(0,.02)],tuple(c+ux*sx*(hw_+.002)),phm).rotation_euler=q;lathe([(.0225,.0190),(.0265,.0205),(.0265,.0185)],tuple(c+ux*sx*(hw_+.002)),led).rotation_euler=q
    # trousers and shoes
    jm=fabric((.018,.022,.035),'jean');jf=[f for f in tg if all(rest[i][2]<hipz+(.022 if stand else .06) for i in f)];mesh(P+TN*(.022 if stand==2 else .007 if stand else .012),jf,'jeans',jm,1)
    return R,P
if __name__=='__main__':
    import time;t=time.time();reset(560,560,48);blk=mat('blk',(.012,.012,.014),.38);led=mat('led',(0,0,0),1,emit=(.05,1,.45),es=6);person(phm=blk,led=led,cache='desk');print('built',time.time()-t)
    box((4,4,.05),(0,0,-.03),mat('fl',(.2,.2,.21),.8),0);world((.35,.38,.42),.7);area((1.2,1.6,2.2),(-.9,0,2.5),1,(1,.93,.85),45);area((-1.5,-1.4,2),(.9,0,-.8),1,(.7,.82,1),40)
    for n,l,a,le in(('h_front',(.45,1.05,1.32),(0,-.05,1.2),70),('h_side',(-1.05,.25,1.32),(0,-.05,1.18),62),('h_back',(-.42,-1.55,1.5),(0,0,1.02),42),('h_hand',(.30,.55,1.05),(0,.2,.80),48)):look(l,a,le);render(f'/home/claude/movie/{n}.png');print(n,time.time()-t)
