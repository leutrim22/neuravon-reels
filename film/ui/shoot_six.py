import json,base64,time,sys
from playwright.sync_api import sync_playwright as P
b=lambda d:base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
jwt=b(dict(alg='HS256',typ='JWT'))+'.'+b(dict(sub='00000000-0000-4000-8000-000000000001',exp=int(time.time())+9e6//1,role='authenticated'))+'.x'
ses=dict(access_token=jwt,refresh_token='r',token_type='bearer',expires_in=9000000,expires_at=int(time.time())+9000000,user=dict(id='00000000-0000-4000-8000-000000000001',email='hello@neuravon.dev'))
ck='base64-'+b(ses);S='/dashboard/scans/00000000-0000-4000-8000-0000000001'
with P() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=br.new_context(viewport={'width':1290,'height':555},device_scale_factor=1.6)
    c.add_cookies([dict(name='sb-127-auth-token',value=ck,domain='localhost',path='/')]);g=c.new_page();c.route('**/*',lambda r:r.abort() if 'insights' in r.request.url else r.continue_())
    for n,m,u in(('scan_run','bad',S+'05'),('scan_bad','bad',S+'01'),('scan_ok','ok',S+'02'),('scan_run2','ok',S+'06')):
        open('/home/claude/dash/mode','w').write(m);
        g.set_viewport_size({'width':1080,'height':675});g.goto('http://localhost:3111'+u);g.wait_for_timeout(900);g.evaluate("scrollTo(0,60)");g.wait_for_timeout(200);g.screenshot(path=f'/home/claude/dash/h_{n}_mon.png')
        g.set_viewport_size({'width':760,'height':1000});g.evaluate("scrollTo(0,0)");g.wait_for_timeout(200);g.screenshot(path=f'/home/claude/dash/h_{n}_tall.png',full_page=True)
