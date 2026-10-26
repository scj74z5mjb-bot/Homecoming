# La medición de desborde tiene que poder fallar: con una cajita de 500 px a 320 la tiene que encontrar.
import os
from playwright.sync_api import sync_playwright
P = 'file:///home/user/Homecoming/docs/investigacion/2026-10-26/tanda/index.html'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME')); pg = b.new_page(viewport={'width': 320, 'height': 800})
    pg.goto(P); pg.evaluate("()=>{const d=document.createElement('div');d.style.width='500px';d.style.height='10px';document.querySelector('#q2 .caja').appendChild(d);}")
    print(pg.evaluate("()=>{const W=document.documentElement.clientWidth;return [...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>W+0.5||r.left<-0.5)&&!e.closest('dialog');}).length}"))
    b.close()
