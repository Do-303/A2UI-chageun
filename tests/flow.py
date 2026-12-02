from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'');g.set_default_timeout(5000)
    L=lambda:g.locator('.view:not([hidden]) .surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click()
    head=lambda:L().inner_text().split('\n')[0]
    shot=lambda n:(L().evaluate("e=>e.scrollIntoView()"),g.screenshot(path=f'/tmp/{n}.png'))
    # full chain from start to end using only on-screen buttons
    g.click('#dev');g.locator('#nav button',has_text='관계').click();c('자녀');shot('f1');c('있어요');c('학생·어린아이가 있어요');t=L().inner_text();assert '배우자와 함께' in t and '아이와 함께' in t
    c('다음: 장례 방식(종교)');c('불교');c('다음: 지금 할 일');c('다음: 서류 낼 곳');c('다음: 장례지도사 상담');c('다음: 미리 알고 가기')
    shot('f2');n=0
    while '미리 알고 가기 ' in head():
        c('미리 생각해 둘게요');n+=1
    print('본 항목',n);assert n==12 and '준비 메모' in head() and '가족과 미리 정할 것 (12)' in L().inner_text()
    c('다음: 3일 흐름');c('다음: 상주 예절');c('다음: 화장 일정');c('건너뛰고 장례 후 할 일 보기');c('다음: 낼 서류 확인');c('시간 순서로 보기');print('끝까지 연결 OK')
    # prep guide: back, later, memo
    start=lambda:L().get_by_role('button',name='장례식장에서 무엇을').click()
    g.reload();start();c('가서 정할게요');assert '2/12' in head();c('이전');assert L().locator('button.picked').inner_text().strip().endswith('가서 정할게요')
    c('미리 생각해 둘게요');c('준비 메모 보기');t=L().inner_text();assert '장례 방식: 고인이 남긴 뜻' in t and '장례 일정: 입관과 발인' in t
    # cost example
    c('비용 예시 보기');L().get_by_role('button',name='100명쯤').click();c('예시 자세히 보기');t=L().inner_text();assert '실속 · 약 441만원' in t and '여유' in t;shot('f5')
    # questions keep a way back
    g.reload();start();c('가서 정할게요');g.fill('#q','수의 얼마야');g.click('#send');c('하던 안내 이어가기');assert '2/12' in head()
    g.fill('#q','관 가격');g.click('#send');c('미리 알고 가기에서 보기');assert L().locator('.hello').inner_text()=='관';shot('f3')
    g.click('#home');L().get_by_role('button',name='장례식장은 어떻게').click();L().get_by_text('지금 장례식장을 구해야 해요').click();assert L().locator('.hallcost').count()==6;h=L().locator('.hallcost').first;h.locator('summary').click();h.get_by_role('button',name='자세히').click();assert '요금 (일부)' in h.inner_text()
    g.click('#home');shot('f0')
    g.set_viewport_size({'width':360,'height':640});g.reload();g.screenshot(path='/tmp/f4.png');print(errs,g.evaluate('document.body.scrollWidth'))
