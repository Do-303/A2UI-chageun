from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'');g.set_default_timeout(5000)
    L=lambda:g.locator('.surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click()
    head=lambda:L().inner_text().split('\n')[0]
    shot=lambda n:(L().evaluate("e=>e.scrollIntoView()"),g.screenshot(path=f'/tmp/{n}.png'))
    # full chain from start to end using only on-screen buttons
    L().get_by_role('button',name='지금 뭐부터').click();c('자녀');shot('f1');c('있어요');c('학생·어린아이가 있어요');t=L().inner_text();assert '배우자와 함께' in t and '아이와 함께' in t
    c('다음: 장례 방식(종교)');c('불교');c('다음: 지금 할 일');c('다음: 서류 낼 곳');c('다음: 장례지도사 상담');c('다음: 고를 것 정하기')
    shot('f2');n=0
    while '고를 것 ' in head():
        L().locator('.Column>button').first.click();n+=1
    print('고른 항목',n);assert n==12 and '요약' in head() and '정한 것 (12)' in L().inner_text()
    c('다음: 3일 흐름');c('다음: 상주 예절');c('다음: 화장 일정');c('건너뛰고 장례 후 할 일 보기');c('다음: 낼 서류 확인');c('시간 순서로 보기');print('끝까지 연결 OK')
    # picks: burial skips urn, own text, back, later
    g.reload();c('수의·관 고르기');c('매장');assert '2/11' in head();c('이전 질문');assert L().locator('button.picked').inner_text().strip().endswith('매장')
    c('화장');assert '2/12' in head();c('적은 걸로 다음');assert '직접 적은' in L().locator('.err').inner_text();L().locator('.field input').fill('가족장 2일');c('적은 걸로 다음');assert '3/12' in head()
    L().locator('.field input').fill('고향 선산');c('적은 걸로 다음');c('상담 후 결정 (넘어가기)');c('지금까지 요약 보기');t=L().inner_text();assert '모실 곳: 고향 선산' in t and '장례 일정: 가족장 2일' in t
    # questions keep a way back
    g.reload();c('수의·관 고르기');c('화장');g.fill('#q','수의 얼마야');g.click('#send');c('하던 안내 이어가기');assert '2/12' in head()
    g.fill('#q','관 가격');g.click('#send');c('고르러 가기');assert L().locator('.hello').inner_text()=='관';shot('f3')
    g.click('#home');c('장례식장');c('수원시연화장 장례식장');c('다음: 장례용품 고르기');assert '1/' in head()
    g.click('#home');shot('f0')
    g.set_viewport_size({'width':360,'height':640});g.reload();g.screenshot(path='/tmp/f4.png');print(errs,g.evaluate('document.body.scrollWidth'))
