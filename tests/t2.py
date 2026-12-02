from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'');g.click('#dev')
    L=lambda:g.locator('.surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click()
    c('방금 돌아가셨어요')
    for r in ['배우자','며느리·사위','부모','형제자매','손주·그 밖','자녀']:
        c(r)
        if r=='자녀': c('확인하기')
        assert '관계: '+r in L().inner_text()
        if r!='자녀': c('관계 다시 고르기')
    g.screenshot(path='/tmp/1.png');c('다음: 장례 방식(종교)');c('불교');c('다음: 지금 할 일');c('다음: 서류 낼 곳');c('다음: 장례지도사 상담');g.screenshot(path='/tmp/2.png')
    c('다음: 고를 것 정하기');c('다음: 빈소를 차릴 때');c('다음: 입관 전');c('다음: 발인 전');c('선택 요약 보기');c('다음: 3일 흐름');c('다음: 상주 예절');g.screenshot(path='/tmp/4.png');c('다음: 화장 일정')
    L().locator('input').fill('2026-11-30T14:30');c('가능한 시점 확인');c('장례 후 할 일 보기');assert '자녀: ' in L().inner_text()
    for q in ['장례지도사는 뭘 해줘?','장례 순서 알려줘','조문객한테 뭐라고 인사해?','입관은 언제 해?','서류 뭐 챙겨요?','사망신고 언제까지','화장 신고 서류','조의금 얼마가 적당해요?','상주 예절']:
        g.click('#home');g.fill('#q',q);g.keyboard.press('Enter');print(q,'->',L().locator('.h').first.inner_text())
    for i in range(12): g.locator('#nav button').nth(i).click()
    print('OK',errs,g.evaluate('document.body.scrollWidth'))
