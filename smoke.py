from pathlib import Path
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"))
    for width in (390, 1280):
        page = browser.new_page(viewport=dict(width=width,height=900))
        errors=[]
        page.on("pageerror",lambda exc: errors.append(str(exc)))
        page.goto(Path("index.html").resolve().as_uri())
        page.set_default_timeout(2200)
        page.click("#play")
        page.click("#play")
        for i in range(3):
            page.locator(".tabs button").nth(i).click()
            for _ in range(3):
                page.click("#advance")
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            if i==0:
                page.click('#sample')
            if i==1:
                page.press('#slider','Home')
                assert 'Abstain' in page.inner_text('#chart')
                page.press('#slider','End')
                assert 'Fix' in page.inner_text('#chart')
            if i==2:
                page.locator('#lab').screenshot(path=f'/tmp/lab{width}.png',animations='disabled')
                page.click('#parallel')
                page.click('#fail')
                assert '10 s overall' in page.inner_text('#chart')
                assert 'Hold' in page.inner_text('#chart')
        page.click('#related')
        assert 'Parallel fan-out' in page.inner_text('h1')
        page.locator('article').screenshot(path=f'/tmp/lesson{width}.png',animations='disabled')
        page.click('#animate')
        assert page.locator('#flow div.active').count() == 1
        page.click('#animate')
        page.press('#adjust','Home')
        assert '10' in page.inner_text('#bars')
        page.press('#adjust','End')
        assert '5' in page.inner_text('#bars')
        page.get_by_role("button",name="Python",exact=True).click()
        assert 'ThreadPoolExecutor' in page.inner_text('#source')
        page.locator('#study details summary').first.click()
        assert 'release' in page.inner_text('#source')
        assert page.locator('#expected').is_visible()
        page.get_by_role('button',name='Interview',exact=True).click()
        assert page.locator('#questions summary').count() == 2
        page.locator('#questions summary').first.click()
        assert page.locator('#questions p').first.is_visible()
        page.get_by_role('button',name='Experiment',exact=True).click()
        assert page.evaluate("""()=>rows.every((r,i)=>{
          index=i;render();
          if(![0,1,2].every(m=>{
            showMode(m)
            return document.documentElement.scrollWidth<=innerWidth
          }))return false
          return document.querySelector('#source').textContent.includes(String(i+1).padStart(3,'0')) &&
          document.querySelectorAll('#questions summary').length===2 && document.querySelector('h1').textContent===r[0] &&
          document.querySelector("#pythonLink").href.endsWith(paths[i]+"/code/main.py") &&
          document.documentElement.scrollWidth<=innerWidth})""")
        page.click('#practice')
        assert not page.locator('#study').is_visible()
        page.get_by_text('Reveal answer').click()
        assert not errors, errors
        print(width,'passed')
        page.close()
