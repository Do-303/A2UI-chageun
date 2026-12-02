from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.set_default_timeout(5000);g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
    L=lambda:g.locator('.surface').last
    c=lambda n:L().get_by_role('button',name=n,exact=not n.startswith('방금 돌') and True).click()
    for r in ['개신교(기독교)','천주교','불교','무교·전통 방식','아직 모르겠어요']:
        g.reload();L().get_by_role('button',name='지금 뭐부터').click();c('부모');c('다음: 장례 방식(종교)');c(r);c('다음: 지금 할 일');c('다음: 서류 낼 곳');print(r,'OK')
    g.reload();L().get_by_role('button',name='지금 뭐부터').click();c('자녀');c('넘어가기');assert '아이와 함께' not in L().inner_text();c('다음: 장례 방식(종교)')
    print(errs)
