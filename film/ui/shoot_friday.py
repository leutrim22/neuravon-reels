import re
s=open(__file__.replace('shoot_friday','shoot_six')).read();a=s.index("    for n,m,u in");exec(s[:a]+'''
    for n,m,u in(('scan_run','bad',S+'05'),('scan_bad','bad',S+'01'),('scan_ok','ok',S+'02'),('scan_run2','ok',S+'06'),('proj','bad','/dashboard/projects/00000000-0000-4000-8000-00000000000b')):
        open('/home/claude/dash/mode','w').write(m)
        g.set_viewport_size({'width':1080,'height':675});g.goto('http://localhost:3111'+u);g.wait_for_timeout(900);g.evaluate("scrollTo(0,60)");g.wait_for_timeout(200);g.screenshot(path=f'/home/claude/dash/d_{n}_mon.png')
        g.set_viewport_size({'width':760,'height':1000});g.evaluate("scrollTo(0,0)");g.wait_for_timeout(200);g.screenshot(path=f'/home/claude/dash/d_{n}_tall.png',full_page=True)
    for n,m,u in(('scan_run','bad',S+'05'),('scan_bad','bad',S+'01'),('scan_ok','ok',S+'02')):      # a narrower window, bigger letters: readable on a monitor in a wide shot
        open('/home/claude/dash/mode','w').write(m);c3=br.new_context(viewport={'width':720,'height':450},device_scale_factor=2.4);c3.add_cookies([dict(name='sb-127-auth-token',value=ck,domain='localhost',path='/')]);g=c3.new_page();g.goto('http://localhost:3111'+u);g.wait_for_timeout(900);g.evaluate("scrollTo(0,72)");g.wait_for_timeout(200);g.screenshot(path=f'/home/claude/dash/d_{n}_big.png')
    c2=br.new_context(viewport={'width':380,'height':782},device_scale_factor=4,is_mobile=True,has_touch=True)
    c2.add_cookies([dict(name='sb-127-auth-token',value=ck,domain='localhost',path='/')]);g=c2.new_page();c2.route('**/*',lambda r:r.abort() if 'insights' in r.request.url else r.continue_())
    for n,m,u in(('run2','ok',S+'06'),('bad','bad',S+'01'),('ok','ok',S+'02'),('proj','bad','/dashboard/projects/00000000-0000-4000-8000-00000000000b')):
        open('/home/claude/dash/mode','w').write(m);g.goto('http://localhost:3111'+u);g.wait_for_timeout(1200);g.screenshot(path=f'/home/claude/dash/d_{n}_phone.png',full_page=True)
''')
