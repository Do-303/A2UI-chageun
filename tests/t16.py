from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
    L=lambda:g.locator('.surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click()
    c('수의·관 고르기');c('다음: 빈소를 차릴 때');c('다음: 입관 전')
    s=L().locator('details.price summary');print(s.all_inner_texts());s.first.click();L().locator('fieldset').first.evaluate("e=>e.scrollIntoView()");g.screenshot(path='/tmp/i1.png')
    for q in ['수의','수의 얼마야?','관 가격 알려줘','관에 넣으면 안 되는 거','유골함 얼마','식대 얼마야','상복','영정사진','제단 꽃','버스 비용','왜 이건 안 보내져','관계가 뭐야','사망신고 언제까지']:
        g.fill('#q',q);g.click('#send');print(q,'->',L().locator('.h').first.inner_text(),'|',g.input_value('#q')=='')
    g.fill('#q','수의');g.press('#q','Enter');c('고르러 가기');assert '입관 전' in L().inner_text();g.fill('#q','수의 가격');g.click('#send');L().evaluate("e=>e.scrollIntoView()");g.screenshot(path='/tmp/i2.png')
    print(errs,g.evaluate('document.body.scrollWidth'))
