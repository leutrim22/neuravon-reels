# His shadow in the doorway, moving: 35 small soft masks (12 a second) that light or darken the full plate f_door.
# He takes his hand off the light switch, turns, walks out, the door closes. Writes shadow7.npz (n,256,144), 1 = lit.
from ep07_set import *
import cv2
Y=3.2;DX=-.35;FN=35
def part(p):me=D.meshes.new('m');me.from_pydata([(-x,Y-.25,z) for x,z in p],[],[tuple(range(len(p)))]);me.update();o=add(me,'man',D.materials['inv']);return o
def limb(x,z,a,l,w0,w1,b=0,l2=0,w2=0):      # hangs from (x,z), swings by a; the lower half bends by b
    s_,c=math.sin(a),-math.cos(a);x1,z1=x+l*s_,z+l*c;n=lambda s_,c,w:(-c*w,s_*w);q=n(s_,c,w0);r=n(s_,c,w1);P=[part([(x-q[0],z-q[1]),(x1-r[0],z1-r[1]),(x1+r[0],z1+r[1]),(x+q[0],z+q[1])])]
    P.append(part([(x1+w1*math.cos(t),z1+w1*math.sin(t)) for t in np.linspace(0,6.28,16,endpoint=False)]))
    if l2:P+=limb(x1,z1,a+b,l2,w1,w2)
    return P
def man(x,arm,bend,step,wide=1.):
    P=[part([(x+.082*wide*math.cos(t),1.70+.118*math.sin(t)) for t in np.linspace(0,6.28,28,endpoint=False)]),part([(x-.045,1.42),(x+.045,1.42),(x+.05,1.64),(x-.05,1.64)])]
    t=np.array([(-.15,.86),(-.165,1.0),(-.17,1.2),(-.21,1.36),(-.19,1.43),(-.10,1.47),(0,1.50),(.10,1.47),(.19,1.43),(.21,1.36),(.17,1.2),(.165,1.0),(.15,.86)]);t[:,0]=t[:,0]*wide+x;P.append(part([tuple(q) for q in t]))
    P+=limb(x+.18*wide,1.40,arm,.29,.052,.042,bend,.30,.034);P+=limb(x-.18*wide,1.40,-.12-.5*step,.29,.052,.042,.15,.27,.034)
    P+=limb(x+.075*wide,.90,.05+.42*step,.44,.080,.058,-.25*abs(step),.46,.045);P+=limb(x-.075*wide,.90,-.05-.42*step,.44,.080,.058,-.25*abs(step),.46,.045);return P
reset(288,512,24);office('door');l,a,le,f=CAM['office'];look(l,a,le,f,2.05);s=bpy.context.scene;s.render.image_settings.color_mode='RGB'
door=list(D.collections['door'].objects)
def shoot(n):render(f'/tmp/sq_{n}.png');return cv2.imread(f'/tmp/sq_{n}.png',-1).astype(np.float32)/65535
S_=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
full=shoot('full');x0=[o.location.x for o in door];out=[]
for o in door:o.location.x+=50
door[0].location.x=x0[0]+3;dark=shoot('dark')
for o,x in zip(door,x0):o.location.x=x
for k in range(FN):
    t=.3+k/12.;w=S_(1.15,2.35,t);turn=S_(.85,1.3,t);cl=S_(2.15,3.0,t);x=.36-.06*S_(.3,.9,t)-.0*w-.98*w;st=math.sin((t-1.15)*7.2)*S_(1.1,1.35,t)
    P=man(x,2.0-1.85*S_(.45,.95,t),.35-.2*S_(.45,.95,t),st,1-.38*turn);ghost(P);door[1].location.x=x0[1]-.86*cl
    q=shoot(k);d=np.clip((full-dark).sum(2),1e-4,None);m=(q-dark).sum(2)/d;m[d<.05]=np.nan;out.append(m)
    for o in P:D.objects.remove(o)
np.savez_compressed('shadow7_raw.npz',m=np.array(out,np.float16),d=(full-dark).sum(2));print('SEQ')
