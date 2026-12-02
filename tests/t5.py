from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'');g.click('#dev')
    L=lambda:g.locator('.surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click()
    pick=lambda grp,o:L().locator('fieldset',has=g.locator('legend',has_text=grp)).first.locator('label',has_text=o).click()
    g.locator('#nav button',has_text='고를 것').click()
    pick('장례 방식','화장');pick('모실 곳','자연장');L().evaluate("e=>e.scrollIntoView()");g.screenshot(path='/tmp/1.png')
    c('다음: 빈소를 차릴 때');pick('빈소 크기','작게');c('다음: 입관 전');assert '유골함' in L().inner_text();pick('수의','평소 옷');pick('관','상담 후');L().evaluate("e=>e.scrollIntoView()");g.screenshot(path='/tmp/2.png')
    c('다음: 발인 전');c('선택 요약 보기');t=L().inner_text();print(t[:420]);L().evaluate("e=>e.scrollIntoView()");g.screenshot(path='/tmp/3.png')
    c('선택 고치기');assert L().locator('input:checked').count()==2
    pick('장례 방식','매장');c('다음: 빈소를 차릴 때');c('다음: 입관 전');assert not L().locator('legend',has_text='유골함').count()
    c('다음: 발인 전');c('선택 요약 보기');assert '유골함' not in L().inner_text()
    for q in ['수의는 꼭 해야 해?','유골함 어떻게 골라','강매하면 어떡해','영정사진','관에 휴대폰 넣어도 돼?','화장 신고 서류','서류 뭐 챙겨요?','조의금 얼마']:
        g.click('#home');g.fill('#q',q);g.keyboard.press('Enter');print(q,'->',L().locator('.h').first.inner_text())
    print(errs,g.evaluate('document.body.scrollWidth'))
