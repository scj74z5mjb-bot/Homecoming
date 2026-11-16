# Prueba de la pagina: sin desborde a lo ancho a 320 y 440 (dia y noche), todas las fotos cargan, la pregunta 9 (Ajustes) abre en grande sus fotos de mas (noche y hojas)
# y la 13 la de 440,
# «Copiar mis respuestas» arma el texto correcto (portapapeles de verdad) y la barra fija no tapa la ultima pregunta al final.
# ROMPER=ancho mete un bloque de 600 px (tiene que fallar el desborde); ROMPER=copia cambia el texto esperado (tiene que fallar la copia);
# ROMPER=consola escribe un console.error (tiene que fallar por errores).
import os, sys, json
from playwright.sync_api import sync_playwright
URL = os.environ.get('URL', 'http://127.0.0.1:8765/index.html')
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
ROMPER = os.environ.get('ROMPER', '')
fallas, res = [], {}
def ok(c, m):
    if not c: fallas.append(m)
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME)
    for w, h in ((320, 568), (440, 956)):
        for tema in ('light', 'dark'):
            ctx = br.new_context(viewport={'width': w, 'height': h}, color_scheme=tema)
            ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=URL.split('/index')[0])
            pg = ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            # console.error tambien cuenta, menos el 404 del favicon.ico (el servidor local no lo tiene; la pagina no lo pide)
            pg.on('console', lambda m: m.type == 'error' and not ('404' in m.text and 'favicon' in (m.location or {}).get('url', '') + m.text) and errs.append('console: ' + m.text + ' @ ' + str((m.location or {}).get('url', ''))))
            pg.on('requestfailed', lambda r: 'favicon.ico' not in r.url and errs.append('pedido fallido: ' + r.url))
            pg.on('response', lambda r: r.status >= 400 and 'favicon.ico' not in r.url and errs.append(f'{r.status} {r.url}'))
            pg.goto(URL); pg.wait_for_load_state('networkidle')
            if ROMPER == 'ancho':
                pg.evaluate("document.querySelector('.q').insertAdjacentHTML('beforeend','<div style=\"width:600px;height:4px\"></div>')")
            if ROMPER == 'consola':
                pg.evaluate("console.error('falla a proposito')")
            pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')")
            pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(1500)
            d = pg.evaluate("""()=>{const W=document.documentElement.clientWidth;const anchos=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>W+0.5||r.left<-0.5)&&!e.closest('.lb')}).map(e=>e.tagName+'.'+e.className).slice(0,5);
              const imgs=[...document.querySelectorAll('.q img')];return {sw:document.documentElement.scrollWidth,W,anchos,
              imgs:imgs.length,rotas:imgs.filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.getAttribute('src')),tamanos:[...new Set(imgs.map(i=>i.naturalWidth+'x'+i.naturalHeight))],
              preguntas:document.querySelectorAll('.q').length,
              bar:document.querySelector('.bar').getBoundingClientRect().top,ultima:document.querySelector('.know').getBoundingClientRect().bottom}}""")
            k = f'{w}-{tema}'; res[k] = d
            ok(d['sw'] <= d['W'] and not d['anchos'], f'{k}: desborde {d["sw"]}>{d["W"]} {d["anchos"]}')
            ok(not d['rotas'], f'{k}: fotos rotas {d["rotas"]}')
            ok(d['preguntas'] == 14, f'{k}: {d["preguntas"]} preguntas')
            ok(d['imgs'] == 30, f'{k}: {d["imgs"]} fotos (tienen que ser 30)')
            ok(d['ultima'] <= d['bar'], f'{k}: la barra tapa lo ultimo ({d["ultima"]} > {d["bar"]})')
            # recomendadas y copiar
            pg.click('#rec'); pg.click('#copy'); pg.wait_for_timeout(300)
            clip = pg.evaluate('navigator.clipboard.readText()')
            esperado = 'Tanda v7.64: 1A 2A 3A 4A 5A 6A 7B 8A 9A 10A 11A 12C 13A 14A' + (' X' if ROMPER == 'copia' else '')
            ok(clip == esperado, f'{k}: recomendadas copio «{clip}»')
            # cambiar dos a mano (tocando la etiqueta) y volver a copiar
            pg.click('label[for=q3C], label:has(#q3C)'); pg.click('label:has(#q7A)'); pg.click('#copy'); pg.wait_for_timeout(300)
            clip2 = pg.evaluate('navigator.clipboard.readText()')
            ok(clip2 == 'Tanda v7.64: 1A 2A 3C 4A 5A 6A 7A 8A 9A 10A 11A 12C 13A 14A' + (' X' if ROMPER == 'copia' else ''), f'{k}: a mano copio «{clip2}»')
            res[k]['copia'] = [clip, clip2]
            # sin elegir: «faltan»
            pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_load_state('networkidle')
            pg.click('label:has(#q2B)'); pg.click('#copy'); pg.wait_for_timeout(300)
            clip3 = pg.evaluate('navigator.clipboard.readText()')
            ok(clip3 == 'Tanda v7.64: 2B · faltan 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14', f'{k}: parcial copio «{clip3}»')
            # foto en grande
            pg.click('#p1 figure img'); ok(pg.is_visible('#lb'), f'{k}: no abre la foto'); pg.keyboard.press('Escape'); ok(not pg.is_visible('#lb'), f'{k}: no cierra la foto')
            for q, n in (('#p9', 4), ('#p13', 2)):
                pg.click(q + ' figure img'); pg.wait_for_timeout(1200)
                g = pg.evaluate("()=>[...document.querySelectorAll('#lbs img')].map(i=>[i.getAttribute('src'),i.naturalWidth])")
                res[k]['grande' + q] = g
                ok(len(g) == n and all(w == 880 for _, w in g), f'{k}: {q} A en grande trae {g}')
                pg.keyboard.press('Escape')
            # la 14 es una lista de textos, sin fotos: 19 renglones, cada uno con su ingles
            li = pg.evaluate("()=>[...document.querySelectorAll('#p14 .txts li')].filter(l=>l.querySelector('.en')&&l.querySelector('.en').textContent.trim()).length")
            ok(li == 19, f'{k}: la 14 tiene {li} textos')
            # lo que ya esta aprobado no va en la lista de la 14 (segunda revision, 17 oct)
            fuera = pg.evaluate("()=>{const t=document.querySelector('#p14 .txts').textContent;return ['Elegir {name}','Abrir {name}','Redondeado','{amount} por día','Entre {n} días','reparto parejo','Si ni así alcanza'].filter(x=>t.includes(x))}")
            ok(not fuera, f'{k}: la 14 todavia trae {fuera}')
            tit = pg.evaluate("[document.title, document.querySelector('h1').textContent]")
            ok(tit == ['Tanda v7.64 y v7.65', 'Tanda de la v7.64 y la v7.65'], f'{k}: titulo {tit}')
            ok(not errs, f'{k}: errores {errs}')
            ctx.close()
    br.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
print('FALLAS:', json.dumps(fallas, ensure_ascii=False, indent=1) if fallas else 'ninguna')
sys.exit(1 if fallas else 0)
