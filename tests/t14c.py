from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
    g.get_by_role('button',name='장례식장',exact=True).click();g.get_by_role('button',name='수원시연화장 장례식장').click()
    # record what the confirm button does, without launching an external phone app
    g.evaluate("window.__t=[];document.getElementById('call-go').addEventListener('click',e=>{window.__t.push(e.currentTarget.getAttribute('href'));e.preventDefault()})")
    g.locator('.surface').last.locator('a[href^="tel:"]').first.click();assert g.evaluate('__t')==[];g.click('#call-go');g.wait_for_timeout(200)
    print(g.evaluate('__t'),g.locator('#call').is_visible())
    g.get_by_role('button',name='다른 장례식장 보기').last.click();print(g.locator('.surface').last.inner_text()[:20],errs)
