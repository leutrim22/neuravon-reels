import re
s=open(__file__.replace('shoot_museum','shoot_six')).read();a=s.index("    for n,m,u in");exec(s[:a]+'''
    c2=br.new_context(viewport={'width':380,'height':782},device_scale_factor=4,is_mobile=True,has_touch=True)
    c2.add_cookies([dict(name='sb-127-auth-token',value=ck,domain='localhost',path='/')]);g=c2.new_page();c2.route('**/*',lambda r:r.abort() if 'insights' in r.request.url else r.continue_())
    for n,m,u in(('run','bad',S+'05'),('run2','ok',S+'06'),('bad','bad',S+'01'),('ok','ok',S+'02')):
        open('/home/claude/dash/mode','w').write(m);g.goto('http://localhost:3111'+u);g.wait_for_timeout(1200);g.screenshot(path=f'/home/claude/dash/q_{n}_phone.png',full_page=True)
''')
