# ¿La página se va de lado en WebKit? Mide scrollWidth contra clientWidth en la bienvenida, con movimiento y con reducir movimiento, de día y de noche,
# y dice qué elemento se sale más a la derecha (sin contar los que recorta un contenedor, como la cámara de la escena). Sirve para comparar la Q sin tocar (593c911a) con la Q con cielo: si dan lo mismo, no viene de este paquete.
# Uso: python3 -I ancho_webkit.py ruta/a/index.html   (sale con 1 si alguna se va de lado; imprime el md5 de lo que mide)
# No mira pseudoelementos ni transform: si el desborde viene de ahí, dice «DE LADO» sin nombrar el elemento. Es WebKit de Linux, no Safari de iOS.
import sys, os, hashlib
from playwright.sync_api import sync_playwright
SALE = """(()=>{const cw=document.documentElement.clientWidth;let m=null;const corta=e=>{for(let a=e.parentElement;a&&a!==document.body;a=a.parentElement){const o=getComputedStyle(a).overflowX;if(o!='visible')return true}return false};
for(const e of document.querySelectorAll('body *')){const r=e.getBoundingClientRect();if(r.width&&!corta(e)&&r.right>cw+.5&&(!m||r.right>m.r))m={r:Math.round(r.right),q:e.tagName+(e.id?'#'+e.id:'')+(e.className&&typeof e.className=='string'?'.'+e.className.split(' ')[0]:'')}}
return [document.documentElement.scrollWidth,cw,m]})()"""
url = 'file://' + os.path.abspath(sys.argv[1]); malos = 0
print('mide', hashlib.md5(open(sys.argv[1], 'rb').read()).hexdigest()[:8])
with sync_playwright() as p:
    b = p.webkit.launch()
    for w, h in ((320, 568), (360, 740), (375, 667), (390, 844), (440, 956)):
        for tema in ('light', 'dark'):
            for rm in ('no-preference', 'reduce'):
                pg = b.new_page(viewport={'width': w, 'height': h}, color_scheme=tema, reduced_motion=rm)
                pg.goto(url); pg.add_style_tag(content='#mqBar{display:none!important}'); pg.evaluate("dispatchEvent(new Event('resize'))"); pg.wait_for_timeout(1200)
                sw, cw, m = pg.evaluate(SALE); malo = sw > cw; malos += malo
                print(f'{w}x{h} {tema} {"quieta" if rm == "reduce" else "mueve"}', 'DE LADO' if malo else 'bien', f'{sw}>{cw}' if malo else f'{sw}={cw}', m or ''); pg.close()
    b.close()
print('de lado:', malos)
sys.exit(1 if malos else 0)
