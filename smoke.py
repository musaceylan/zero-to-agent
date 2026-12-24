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
        assert page.evaluate("""()=>rows.every((r,i)=>{
          index=i;render();return document.querySelector('h1').textContent===r[0] &&
          document.querySelector("#pythonLink").href.endsWith(paths[i]+"/code/main.py") &&
          document.documentElement.scrollWidth<=innerWidth})""")
        page.click('#practice')
        page.get_by_text('Reveal answer').click()
        assert not errors, errors
        print(width,'passed')
        page.close()
