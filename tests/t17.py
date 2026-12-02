from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));errs=[]
    for w,ht in [(390,844),(360,640)]:
        g=b.new_page(viewport={'width':w,'height':ht});g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
        g.screenshot(path=f'/tmp/h{w}.png');n=g.locator('.menu button').count()
        for i in range(n):
            g.reload();x=g.locator('.menu button').nth(i);label=x.inner_text().split('\n')[0];x.click();print(label,'->',g.locator('.surface').last.inner_text().split('\n')[0])
        if w==390:
            g.reload();g.get_by_role('button',name='장례식장',exact=True).click();g.screenshot(path='/tmp/h2.png')
        print(g.evaluate('document.body.scrollWidth'),g.evaluate("(()=>{const m=document.getElementById('chat');return m.scrollHeight-m.clientHeight})()"))
    print(errs)
