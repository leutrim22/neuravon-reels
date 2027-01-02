# small repairs on finished plates: calm the folds of the apron in the wide shot, take the tail off one brow
import cv2,numpy as np,os
a=cv2.imread('y_wide.png')
if not os.path.exists('y_wide_raw.png'):cv2.imwrite('y_wide_raw.png',a)
a=cv2.imread('y_wide_raw.png').astype(np.float32);b,g_,r=cv2.split(a);m=((r>60)&(r>g_*1.9)&(g_>b*1.25)).astype(np.uint8);z=np.zeros_like(m);z[1100:1395,440:735]=1;m=cv2.morphologyEx(m*z,cv2.MORPH_OPEN,np.ones((9,9)));n,l,s,_=cv2.connectedComponentsWithStats(m);k=1+np.argmax(s[1:,4]);m=cv2.morphologyEx((l==k).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15)));print(s[k])
f=m.astype(np.float32);e=cv2.GaussianBlur(cv2.erode(f,np.ones((9,9))),(0,0),4)[...,None]*.85;low=cv2.GaussianBlur(a*f[...,None],(0,0),34)/np.maximum(cv2.GaussianBlur(f,(0,0),34),1e-3)[...,None];fine=a-cv2.GaussianBlur(a,(0,0),5)
cv2.imwrite('y_wide.png',np.clip(a*(1-e)+(low+fine*.6)*e,0,255).astype(np.uint8))
for n_ in('y_cold','y_coldb','y_coldh'):
    p=cv2.imread(n_+'.png');k=np.zeros(p.shape[:2],np.uint8);cv2.line(k,(312,704),(352,712),255,15);cv2.imwrite(n_+'.png',cv2.inpaint(p,k,9,cv2.INPAINT_TELEA))
def fire(n_):      # the oven windows burn white in the render: give them their orange back
    p=cv2.imread(n_+'.png').astype(np.float32);m=((p.min(2)>150)&(p[...,2]>p[...,0]*1.02)).astype(np.uint8);z=np.zeros_like(m)
    if 'wide' in n_:z[:1000,830:]=1
    else:z[:1285,640:]=1
    m=m*z;k=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((41,41)));k=cv2.dilate(k,np.ones((45,45)))*z*(p.min(2)>95);w=cv2.GaussianBlur(k.astype(np.float32),(0,0),3)*np.clip((p.max(2)-150)/90,0,1);yy,xx=np.mgrid[0:p.shape[0],0:p.shape[1]].astype(np.float32);f=.90+.10*np.sin(xx/37+np.sin(yy/23)*1.3);w=w[...,None];print(n_,k.mean())
    t=p*np.stack([.20*f,.56*f,1.0*np.ones_like(f)],-1);cv2.imwrite(n_+'.png',np.clip(p*(1-w*.9)+t*w*.9,0,255).astype(np.uint8))
for n_ in('y_wide','y_cold','y_smile'):
    if os.path.exists(n_+'.png'):
        if not os.path.exists(n_+'_f.png'):cv2.imwrite(n_+'_f.png',cv2.imread(n_+'.png'))
        cv2.imwrite(n_+'.png',cv2.imread(n_+'_f.png'));fire(n_)
