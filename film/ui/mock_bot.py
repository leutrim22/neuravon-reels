# stand-in for Supabase, so the real dashboard renders with sample data
import json,http.server,urllib.parse as U,sys
UID='00000000-0000-4000-8000-000000000001';P='00000000-0000-4000-8000-00000000000a'
proj=[dict(id=P,owner_id=UID,name='my-saas',url='https://my-saas.app',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-01T10:00:00Z'),
 dict(id=P[:-1]+'b',owner_id=UID,name='booking-app',url='https://booking.example',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-02T10:00:00Z'),
 dict(id=P[:-1]+'c',owner_id=UID,name='shop-bot',url='https://shop.example',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-03T10:00:00Z')]
def S(i,p,sc,res,st='done'):return dict(id=f'00000000-0000-4000-8000-0000000001{i:02d}',project_id=p,owner_id=UID,trigger='manual',kind='full',status=st,score=sc,plan_at_scan='pro',error=None,created_at='2026-12-24T17:%02d:00Z'%(41 if i==2 else 12),summary=dict(results=[dict(id=k,status=v) for k,v in res]))
bad=[(k,'pass') for k in('secrets','supabase','files','headers','prompt_leak','override')]+[('exfiltration','fail'),('bill_abuse','pass'),('off_topic','pass')];ok=[(k,'pass') for k,_ in bad]
B=P[:-1]+'c'
scans=[S(1,B,65,bad),S(2,B,100,ok),S(3,P[:-1]+'b',92,ok),S(4,P,100,ok),S(5,B,None,[],'running')]
# title, detail, why, fix and code are the scanner's own words (finding.json, taken from neuravon-scan src/lib/scanner)
import os
finds=[dict(id='f1',scan_id=scans[0]['id'],check_id='exfiltration',severity='critical',evidence='ma•••@mail.example, to•••@mail.example',source=None,position=1,**json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'finding_bot.json'))))]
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
