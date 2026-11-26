import sys
from playwright.sync_api import sync_playwright
base,tag=sys.argv[1],sys.argv[2]; sels=sys.argv[3:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in [(1440,900),(390,844)]:
        pg=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1).new_page()
        pg.goto(base,wait_until='load'); pg.wait_for_timeout(1500); pg.evaluate("document.documentElement.style.scrollBehavior='auto'")
        pg.screenshot(path=f'/workspace/marker32-luxe/shots/{tag}-{w}-hero.png')
        print(w,'ov',pg.evaluate('document.documentElement.scrollWidth-innerWidth'), pg.evaluate("[...document.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).slice(0,5).map(e=>e.tagName+'.'+e.className)"))
        for s in sels:
            pg.evaluate(f"document.querySelector('{s}').scrollIntoView()"); pg.wait_for_timeout(1600)
            pg.screenshot(path=f'/workspace/marker32-luxe/shots/{tag}-{w}-{s.strip(".#")}.png')
    b.close()
