import sys
from setb import *
import setb
def go(name,build,cam):
    reset(1152,2048,1);build();look(*cam);s=bpy.context.scene;s.cycles.use_denoising=False;s.cycles.max_bounces=0;s.view_layers[0].use_pass_z=True;s.camera.data.dof.use_dof=False
    im=s.render.image_settings
    try:im.media_type='MULTI_LAYER_IMAGE'
    except Exception as e:print(e)
    im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';s.render.filepath=f'/home/claude/movie/z_{name}.exr';bpy.ops.render.render(write_still=True)
    import OpenEXR;p=OpenEXR.File(f'/home/claude/movie/z_{name}.exr',separate_channels=True)
    al={}
    for q in p.parts:
        al.update(q.channels)
    print('channels',list(al));ch=al;k=[c for c in ch if 'epth' in c or c.endswith('.Z') or c.endswith('.V')][0];a=np.array(ch[k].pixels,np.float32);print(name,k,a.shape,a.min(),np.median(a));np.save(f'zz_{name}.npy',a)
# python3 dep.py <plate name> <room camera>   (or: <plate name> ext_night | ext_dawn)
import room,ext
if __name__=='__main__':
    n,c=sys.argv[1:3]
    if c.startswith('ext_'):go(n,lambda:ext.ext(c=='ext_dawn'),((-3.6,-19,10.2),(.15,0,16.4),50))
    else:go(n,lambda:room.room(0,'night'),room.CAM[c])
