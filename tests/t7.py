from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
    L=lambda:g.locator('.surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click()
    def pick(i,o):L().locator('fieldset').nth(i).locator('label',has_text=o).click()
    c('방금 돌아가셨어요');c('자녀');L().evaluate("e=>e.scrollIntoView()");g.screenshot(path='/tmp/1.png')
    Y,A,N='학생·어린아이가 있어요','성인 자녀만 있어요','없어요'
    for sp in ['있어요','없어요']:
        for k in [Y,A,N]:
            pick(0,sp);pick(1,k);c('확인하기');t=L().inner_text()
            assert ('배우자와 함께' in t)==(sp=='있어요') and ('아이와 함께' in t)==(k==Y) and ('성인 자녀와 함께' in t)==(k==A)
            c('관계 다시 고르기');c('자녀')
    pick(0,'있어요');c('넘어가기');assert '함께' not in L().inner_text().split('재산')[0].replace('함께 살','').replace('함께 챙','')
    c('관계 다시 고르기');c('부모');assert '아이와 함께' not in L().inner_text()
    print('OK',errs)
