# the rolling egg: one [x,y,z,roll,tilt] for every film frame.  python3 ep11_seq.py -> roll.json (falls), stop.json (caught by her fingers at STOP)
import json,math,sys
ER=.0222;DZ=.753;EX=.168;STOP=float(sys.argv[1]) if len(sys.argv)>1 else .262
K=[]
for i in range(44):
    t=i/24;y=.44-(.16*t+.124*t*t);v=.16+.248*t;te=1.35;ro=y/ER
    if t<te:K.append([EX+.012*math.sin(t*2.2),y,DZ+ER,ro,.10*math.sin(t*3.1+.4)])
    else:
        u=t-te;K.append([EX+.012*math.sin(te*2.2)-.01*u,-.0-(.495)*u-.004,DZ+ER-4.9*u*u,-(.495*u)/ER*1.2,.10*math.sin(te*3.1+.4)+.9*u])
json.dump(K,open('roll.json','w'))
K=[];y=.455;v=.34;n=0
for i in range(40):
    t=i/24;y1=.455-.30*t
    tc=(.455-STOP)/.30
    if t>=tc:u=t-tc;y1=STOP+.0075*math.exp(-u*5)*abs(math.sin(u*9))
    K.append([EX-.004+.006*math.sin(min(t,tc)*2.),y1,DZ+ER,y1/ER,.07*math.sin(min(t,tc)*4)])
json.dump(K,open('stop.json','w'));print('contact at frame',tc*24)
