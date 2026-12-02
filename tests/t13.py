from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
    first=g.locator('.surface').first
    bg=lambda x:x.evaluate("e=>getComputedStyle(e).backgroundColor")
    bs=first.locator('.Column>button');print('처음 색', {bg(bs.nth(i)) for i in range(bs.count())})
    x=bs.nth(0);box=x.bounding_box();g.mouse.move(box['x']+20,box['y']+20);g.mouse.down();g.wait_for_timeout(200);print('누르는 중',bg(x));g.mouse.up();g.wait_for_timeout(200)
    assert first.locator('button.picked').count()==1;print('누른 뒤',bg(x),x.get_attribute('class'))
    g.locator('#chat').evaluate('m=>m.scrollTop=0');g.screenshot(path='/tmp/k.png');bs.nth(2).click();assert first.locator('button.picked').count()==1
    g.reload();L=g.locator('.surface').last;L.get_by_role('button',name='장례식장').click();L=g.locator('.surface').last;L.get_by_role('button',name='이 위치로 찾기').click();assert L.locator('button.picked').count()==0
    print(errs)
