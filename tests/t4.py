from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':390,'height':844})
    g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'');g.click('#dev');g.locator('#nav button').nth(3).click()
    L=g.locator('.surface').last;L.get_by_text('서류는 언제 받나요?',exact=True).evaluate("e=>e.scrollIntoView()");g.screenshot(path='/tmp/5.png')
    for q in ['서류는 언제부터 받을 수 있어?','사망진단서 언제 받아?','유공자 증명서 언제 받아','서류 뭐 챙겨요?','서류 어디에 제출해?','사망진단서 어디에 내?','화장 신고 서류','사망신고 언제까지']:
        g.click('#home');g.fill('#q',q);g.keyboard.press('Enter');print(q,'->',g.locator('.surface').last.locator('.h').first.inner_text(),'|',g.locator('.surface').last.locator('summary').all_inner_texts()[:2])
    g.locator('#nav button').nth(4).click();g.locator('.surface').last.evaluate("e=>e.scrollIntoView()");g.screenshot(path='/tmp/6.png')
