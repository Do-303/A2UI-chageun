from playwright.sync_api import sync_playwright
FAKE="""
window.__spoken=[];window.__say='';
window.SpeechRecognition=window.webkitSpeechRecognition=class{start(){setTimeout(()=>{if(window.__err){this.onerror({error:window.__err})}else{const r=[{0:{transcript:window.__say},isFinal:true}];this.onresult({results:r})}this.onend()},50)}stop(){}};
Object.defineProperty(window,'speechSynthesis',{value:{speak:u=>window.__spoken.push(u.text),cancel(){}}});
"""
with sync_playwright() as p:
    b=p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if __import__('os').path.exists('/usr/bin/google-chrome') else {}));g=b.new_page(viewport={'width':360,'height':640});errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script(FAKE);g.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
    assert g.evaluate('window.__spoken.length')==0 and '조용히 듣기' not in g.content()
    g.screenshot(path='/tmp/m1.png')
    for s in ['장례식장 찾아줘','서류 어디서 받아?','수의 골라야 해','조문객한테 어떻게 인사해','방금 돌아가셨어요','사고로 돌아가셨어요','조의금 얼마','처음으로']:
        g.evaluate('s=>{window.__say=s;window.__spoken=[]}',s);g.click('#mic');g.wait_for_timeout(600)
        print(s,'->',g.locator('.surface').last.inner_text().split('\n')[0],'| 읽음:',g.evaluate('window.__spoken[0]||null'))
    n=g.evaluate('window.__spoken.length');g.get_by_role('button',name='장례식장',exact=True).last.click();g.wait_for_timeout(300);assert g.evaluate('window.__spoken.length')==n
    g.evaluate("window.__err='not-allowed'");g.click('#mic');g.wait_for_timeout(300);print(g.inner_text('#status'));g.screenshot(path='/tmp/m2.png')
    print(errs,g.evaluate('document.body.scrollWidth'))
