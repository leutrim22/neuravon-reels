# stand-in for Supabase, so the real dashboard renders with sample data
import json,http.server,urllib.parse as U,sys
UID='00000000-0000-4000-8000-000000000001';P='00000000-0000-4000-8000-00000000000a'
proj=[dict(id=P,owner_id=UID,name='my-saas',url='https://my-saas.app',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-01T10:00:00Z'),
 dict(id=P[:-1]+'b',owner_id=UID,name='booking-app',url='https://booking.example',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-02T10:00:00Z'),
 dict(id=P[:-1]+'c',owner_id=UID,name='shop-bot',url='https://shop.example',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-03T10:00:00Z')]
def S(i,p,sc,res,st='done'):return dict(id=f'00000000-0000-4000-8000-0000000001{i:02d}',project_id=p,owner_id=UID,trigger='manual',kind='full',status=st,score=sc,plan_at_scan='pro',error=None,created_at='2026-12-22T01:30:00Z',summary=dict(results=[dict(id=k,status=v) for k,v in res]))
bad=[('secrets','fail'),('supabase','fail'),('files','pass'),('headers','fail')];ok=[(k,'pass') for k,_ in bad]
scans=[S(1,P,4,bad),S(2,P,100,ok),S(3,P[:-1]+'b',92,ok),S(4,P[:-1]+'c',88,ok),S(5,P,None,[],'running')]
def f(i,c,s,t,d,e,x):return dict(id=f'f{i}',scan_id=scans[0]['id'],check_id=c,severity=s,title=t,detail=d,evidence=e,fix=x,code=None,why=None,source=None,position=i)
finds=[f(1,'secrets','critical','OpenAI key in your browser code','Anyone who opens developer tools can copy this key and spend your money.','main-4f2a.js  sk-pro••••••','Move the OpenAI key to a server route, then delete the exposed key and create a new one.'),
f(2,'supabase','critical',"Table 'profiles' is readable by anyone",'Row level security is off, so the public key in your site opens every row.','GET /rest/v1/profiles → 200','Turn on row level security for profiles and add a policy so each user reads only their own row.'),
f(3,'supabase','high',"Storage bucket 'avatars' lists every file",'Strangers can browse the files your users uploaded.','POST /storage/v1/object/list/avatars → 200','Remove the public list policy on the avatars bucket.'),
f(4,'headers','medium','No clickjacking protection','Another site can place yours in a hidden frame.','X-Frame-Options missing','Send X-Frame-Options: DENY.')]
T=dict(projects=proj,scans=scans,findings=finds,profiles=[dict(id=UID,plan=('pro'))])
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        u=U.urlparse(s.path);q=dict(U.parse_qsl(u.query));one='pgrst.object' in s.headers.get('Accept','')
        if '/auth/v1/user' in u.path:o=dict(id=UID,aud='authenticated',role='authenticated',email='hello@neuravon.dev',app_metadata={},user_metadata={},created_at='2026-12-01T00:00:00Z')
        else:
            t=u.path.split('/')[-1];r=[dict(x) for x in T.get(t,[])]
            for k,v in q.items():
                if v.startswith('eq.'):r=[x for x in r if str(x.get(k))==v[3:]]
            if t=='scans' and 'projects(' in q.get('select',''):
                for x in r:x['projects']=next(p for p in proj if p['id']==x['project_id'])
            if t=='scans' and 'id' not in q:
                import os;m=open('mode').read().strip() if os.path.exists('mode') else 'bad';r=[x for x in r if x['id'][-2:] not in(('02','05') if m=='bad' else ('01','05'))]
            o=(r[0] if r else None) if one else r
        b=json.dumps(o).encode();s.send_response(200 if o is not None else 406);s.send_header('Content-Type','application/json');s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    do_POST=do_GET
    do_HEAD=do_GET
http.server.ThreadingHTTPServer(('127.0.0.1',5999),H).serve_forever()
