from playwright.sync_api import sync_playwright
html=open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'),encoding='utf-8').read()
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}))
    for sb in ['allow-scripts allow-same-origin','allow-scripts allow-same-origin allow-forms']:
        g=b.new_page(viewport={'width':420,'height':860});logs=[];g.on('console',lambda m:logs.append(m.text))
        g.set_content(f'<iframe sandbox="{sb}" style="width:400px;height:840px"></iframe>')
        g.eval_on_selector('iframe','(f,h)=>f.srcdoc=h',html);g.wait_for_timeout(800)
        f=g.frames[1]
        for how in ['button','enter']:
            f.fill('#q','수의');n=f.locator('.surface').count()
            f.get_by_role('button',name='보내기').click() if how=='button' else f.press('#q','Enter')
            g.wait_for_timeout(400);print(sb,'|',how,'| 새 답:',f.locator('.surface').count()>n,'| 남은 글자:',repr(f.input_value('#q')))
        print([l for l in logs if 'sandbox' in l.lower()][:1])
