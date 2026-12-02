from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
    L=lambda:g.locator('.surface').last
    def q(s):
        g.fill('#q',s);g.keyboard.press('Enter');print(s,'|',g.get_attribute('#q','placeholder'),'->',L().locator('.h').first.inner_text())
    for start,qs in [('수의·관 고르기',['수의는 꼭 해야 해?','강매하면 어떡해','관에 넣으면 안 되는 거','사망신고 언제까지']),('조문객 맞는 법을 알려주세요',['인사 어떻게 해','절 해야 해?','조의금 얼마']),('서류',['언제까지 내?','사망신고는?']),('장례를 마쳤어요',['사망신고 언제까지','재산 조회'])]:
        g.reload();L().get_by_role('button',name=start,exact=True).click();print('['+start+']')
        for s in qs:q(s)
        if start.startswith('수의'):
            L().get_by_role('button',name='전체 안내에서 찾기').click();print(' 전체 ->',L().locator('.h').first.inner_text());q('유골함');L().evaluate("e=>e.scrollIntoView()");g.screenshot(path='/tmp/1.png')
    print(errs)
