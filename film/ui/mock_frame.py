# stand-in for Supabase, so the real dashboard renders with sample data
import json,http.server,urllib.parse as U,sys
UID='00000000-0000-4000-8000-000000000001';P='00000000-0000-4000-8000-00000000000a'
proj=[dict(id=P,owner_id=UID,name='my-saas',url='https://my-saas.example',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-01T10:00:00Z'),
 dict(id=P[:-1]+'b',owner_id=UID,name='booking-app',url='https://booking-app.example',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-02T10:00:00Z'),
 dict(id=P[:-1]+'c',owner_id=UID,name='shop-bot',url='https://shop.example',verified_at='2026-12-20T10:00:00Z',verify_token='x',chatbot=None,agent=None,hook_token='h',share_token=None,badge_enabled=False,watch=True,created_at='2026-12-03T10:00:00Z')]
def S(i,p,sc,res,st='done'):return dict(id=f'00000000-0000-4000-8000-0000000001{i:02d}',project_id=p,owner_id=UID,trigger='manual',kind='full',status=st,score=sc,plan_at_scan='pro',error=None,created_at='2026-12-27T09:%02d:00Z'%(41 if i in(2,6) else 24),summary=dict(results=[dict(id=k,status=v) for k,v in res]))
bad=[('secrets','pass'),('supabase','pass'),('files','pass'),('headers','fail')];ok=[(k,'pass') for k,_ in bad]
B=P
scans=[S(1,B,92,bad),S(2,B,100,ok),S(3,P[:-1]+'b',92,ok),S(4,P[:-1]+'c',88,ok),S(5,B,None,[],'running'),S(6,B,None,[],'running')]
# title, detail, why and fix are the scanner's own words (neuravon-scan src/lib/scanner/app-checks.ts and explain.ts)
LK='\n\nLook at my code first, then show me the exact changes and how to confirm the issue is fixed.'
def f(i,c,s,t,d,e,x,w):return dict(id=f'f{i}',scan_id=scans[0]['id'],check_id=c,severity=s,title=t,detail=d,evidence=e,fix='NEURAVON Scan checked my live app and found: '+t+'.\n\n'+x+LK,code=None,why=w,source=None,position=i)
CODE='// next.config.ts (Next.js). On Vercel with another framework, put the same\n// headers in vercel.json under "headers"; on Netlify, in a _headers file.\nconst securityHeaders = [\n  { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains" },\n  { key: "X-Frame-Options", value: "DENY" },\n  { key: "X-Content-Type-Options", value: "nosniff" },\n  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },\n  {\n    key: "Content-Security-Policy-Report-Only",\n    value: "default-src \'self\'; script-src \'self\' \'unsafe-inline\'; style-src \'self\' \'unsafe-inline\'; img-src \'self\' data: https:; connect-src \'self\' https://*.supabase.co wss://*.supabase.co; frame-ancestors \'none\'; base-uri \'self\'",\n  },\n];\n\nconst nextConfig = {\n  async headers() {\n    return [{ source: "/:path*", headers: securityHeaders }];\n  },\n};\nexport default nextConfig;'
finds=[f(1,'headers','medium','Pages can be framed by other sites (clickjacking)','Neither X-Frame-Options nor a CSP frame-ancestors rule is set, so another site can load your app in an invisible frame and trick users into clicking.','X-Frame-Options and frame-ancestors missing',"Add `X-Frame-Options: DENY` and a Content-Security-Policy containing `frame-ancestors 'none'` to every response of my app. Show me the exact config for my framework and host.",'Another site can hide your app in an invisible frame and trick signed-in users into clicking buttons, such as deleting data or changing settings.')]
finds[0]['code']=CODE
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
