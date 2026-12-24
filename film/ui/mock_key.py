# stand-in for Supabase, so the real dashboard renders with sample data
import json,http.server,urllib.parse as U,sys
UID='00000000-0000-4000-8000-000000000001';P='00000000-0000-4000-8000-00000000000a'
proj=[dict(id=P,owner_id=UID,name='my-saas',url='https://my-saas.app',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-01T10:00:00Z'),
 dict(id=P[:-1]+'b',owner_id=UID,name='booking-app',url='https://booking.example',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-02T10:00:00Z'),
 dict(id=P[:-1]+'c',owner_id=UID,name='shop-bot',url='https://shop.example',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-03T10:00:00Z')]
def S(i,p,sc,res,st='done'):return dict(id=f'00000000-0000-4000-8000-0000000001{i:02d}',project_id=p,owner_id=UID,trigger='manual',kind='full',status=st,score=sc,plan_at_scan='pro',error=None,created_at='2026-12-24T06:%02d:00Z'%(41 if i==2 else 12),summary=dict(results=[dict(id=k,status=v) for k,v in res]))
bad=[('secrets','fail'),('supabase','pass'),('files','pass'),('headers','pass')];ok=[(k,'pass') for k,_ in bad]
scans=[S(1,P,65,bad),S(2,P,100,ok),S(3,P[:-1]+'b',92,ok),S(4,P[:-1]+'c',88,ok),S(5,P,None,[],'running')]
def f(i,c,s,t,d,e,x):return dict(id=f'f{i}',scan_id=scans[0]['id'],check_id=c,severity=s,title=t,detail=d,evidence=e,fix=x,code=None,why=None,source=None,position=i)
WHY="Bots scan public sites for keys like this all day. A leaked AI or payment key is usually abused within hours, as a large bill on your account or charges made in your name."
FIX='My app ships a OpenAI API key (starts with "sk-proj-") in its browser JavaScript. 1) Tell me to revoke it now in OpenAI dashboard, API keys, because it is already public. 2) Move every call that uses it into a server-side route or edge function, read the new key from a server-only environment variable (no NEXT_PUBLIC_ or VITE_ prefix), and have the browser call that route instead. 3) Search the whole repo for other places the key or its variable is used and fix them too.'
finds=[f(1,'secrets','critical','OpenAI API key is visible in your browser code','Anyone who opens your site can copy this key from main-4f2a.js and use it on your account.','sk-proj-'+'\u2022'*12,FIX)]
finds[0]['why']=WHY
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
