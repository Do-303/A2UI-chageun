from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
    L=lambda:g.locator('.surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌')).click()
    shot=lambda n:(L().evaluate("e=>e.scrollIntoView()"),g.screenshot(path=f'/tmp/{n}.png'))
    c('장례식장');shot('1')
    for n,must in [('경기도의료원 수원병원 장례식장','하루 26만원'),('수원시연화장 장례식장','관내 50만원')]:
        c(n);t=L().inner_text();assert must in t and '전화로 확인' in t and (('86만 8천원' in t) == ('병원' in n));shot('2' if '병원' in n else '3');c('다른 장례식장 보기')
    L().locator('.field input').fill('수원');c('이 위치로 찾기');c('수원시연화장 장례식장 요금 보기');c('다른 장례식장 보기')
    c('내가 알아본 금액 비교하기 (선택)');F=lambda i,v:L().locator('.field input').nth(i).fill(v)
    for i,v in enumerate(['입력 예','30','2','15000','100']):F(2+i,v)
    c('비교하기');t=L().inner_text();assert '약 160만원' in t and '10명마다 15만원' in t
    c('숫자 고치기');F(0,'100');c('비교하기');assert '약 310만원' in L().inner_text()
    print('OK',errs,g.evaluate('document.body.scrollWidth'))
