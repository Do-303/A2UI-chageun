from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
    L=lambda:g.locator('.surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click()
    shot=lambda n:(L().evaluate("e=>e.scrollIntoView()"),g.screenshot(path=f'/tmp/{n}.png'))
    c('서류');assert L().locator('details').filter(has_text='어디서 받나').filter(has_not_text='createSurface').count()==8;shot('a');c('시간 순서로 보기');c('서류별로 보기')
    c_home=lambda:g.click('#home')
    c_home();c('수의·관 고르기')
    fs=L().locator('fieldset').nth(2);fs.locator('label',has_text='자연장').click();fs.locator('.own').fill('고향 선산');assert fs.locator('input:checked').count()==0
    c('다음: 빈소를 차릴 때');c('다음: 입관 전');c('다음: 발인 전');c('선택 요약 보기');assert '모실 곳: 고향 선산' in L().inner_text()
    c_home();c('장례식장');c('이 위치로 찾기');assert '위치를 적어' in L().inner_text()
    L().locator('.field input').fill('수원 장안구');c('이 위치로 찾기');shot('b')
    c('경기도의료원 수원병원 장례식장 요금 보기');L().locator('.hall').get_by_role('button').click();assert L().locator('iframe').count()==1
    print([a for a in L().locator('a[href^="tel:"]').all_inner_texts()])
    c('다른 장례식장 보기');L().locator('.field input').fill('부산 해운대');c('이 위치로 찾기');assert L().locator('.hall').count()==0
    c('금액·식대 비교하기');c('비교하기');assert '한 곳 이상' in L().locator('.err').inner_text()
    F=lambda i,v:L().locator('.field input').nth(i).fill(v)
    F(0,'100');F(1,'500')
    for i,v in enumerate(['가 (입력 예)','30','3','15000','200']):F(2+i,v)
    L().locator('details').nth(0).locator('summary').click() if not L().locator('details').nth(0).get_attribute('open') is not None else None
    L().locator('details').nth(1).locator('summary').click()
    for i,v in enumerate(['나 (입력 예)','20','3','12000','150']):F(7+i,v)
    c('비교하기');t=L().inner_text();print(t[:300]);assert '약 330만원' in t and '약 440만원' in t;shot('c')
    print(errs,g.evaluate('document.body.scrollWidth'))
