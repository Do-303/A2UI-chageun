from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'');g.click('#dev')
    L=lambda:g.locator('.surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click()
    c('방금 돌아가셨어요');c('자녀');c('넘어가기');c('다음: 장례 방식(종교)')
    for i,k in enumerate(['개신교(기독교)','천주교','불교','무교·전통 방식','아직 모르겠어요']):
        c(k);t=L().inner_text();assert '장례 방식: '+k in t
        if i==1:g.screenshot(path='/tmp/1.png')
        c('다음: 지금 할 일');c('다음: 서류 낼 곳');c('다음: 장례지도사 상담');c('다음: 고를 것 정하기');c('다음: 빈소를 차릴 때');c('다음: 입관 전');c('다음: 발인 전');c('선택 요약 보기');c('다음: 3일 흐름');assert k+': ' in L().inner_text()
        if i==1:g.screenshot(path='/tmp/2.png')
        c('다음: 상주 예절');assert k+' 조문 방식' in L().inner_text()
        if i==1:g.screenshot(path='/tmp/3.png')
        g.locator('#nav button').nth(2).click();print(k,'ok')
    for q in ['기독교 장례는 어떻게 해?','천주교는?','49재가 뭐야','장례 순서 알려줘','서류 뭐 챙겨요?','원불교 장례','조의금 얼마']:
        g.click('#home');g.fill('#q',q);g.keyboard.press('Enter');print(q,'->',L().locator('.h').first.inner_text())
    print(errs,g.evaluate('document.body.scrollWidth'))
