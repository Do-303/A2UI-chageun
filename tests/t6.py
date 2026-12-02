from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));errs=[]
    for w,ht in [(390,844),(360,640)]:
        g=b.new_page(viewport={'width':w,'height':ht});g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
        assert not g.locator('#nav').is_visible() and g.locator('#q').is_visible() and not g.locator('#home').is_visible()
        g.screenshot(path=f'/tmp/s{w}.png')
        for n in g.locator('.surface').last.get_by_role('button').all_inner_texts():
            if n=='조용히 듣기':continue
            g.reload();g.get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click();print(n,'->',g.locator('.surface').last.inner_text().split('\n')[0]);g.click('#home')
        g.fill('#q','수의는 꼭 해야 해?');g.keyboard.press('Enter');g.screenshot(path=f'/tmp/q{w}.png');assert g.locator('#q').is_visible() and not g.locator('#type').count()
    print(errs)
