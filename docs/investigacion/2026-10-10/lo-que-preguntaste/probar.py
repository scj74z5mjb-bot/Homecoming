#!/usr/bin/env python3
# Pruebas de «Lo que me preguntaste».   SP=... CHROME=... python probar.py
# Cada prueba tiene su variante ROTA: se arma un HTML con el defecto que busca y la prueba tiene que fallar (si no, se avisa y sale con error).
# Ojo: la comparacion de los prompts se arma aqui con otro codigo (lineas, no regex) que el de build.py, pero lo escribio la misma persona: falta una revision de otro.
import os, sys, re, subprocess, json
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..', '..'))
import datos as D, build as B
from playwright.sync_api import sync_playwright
SP = os.environ['SP']; HTML = f'{SP}/lo-que-preguntaste/index.html'
CHROME = os.environ.get('CHROME')
def leer(rel): return open(os.path.join(RAIZ, rel), encoding='utf-8').read()
def git(ref, path): return subprocess.run(['git', '-C', RAIZ, 'show', f'{ref}:{path}'], capture_output=True, text=True).stdout
REF = {'@otra:': 'origin/claude/dreamy-faraday-wt46rh', '@beta:': 'origin/beta-prueba'}
def texto_de(f):
    for k, ref in REF.items():
        if f.startswith(k): return git(ref, f[len(k):])
    return leer(f)

# ---------- esperado de cada prompt, armado por lineas
def esperado(box):
    L = texto_de(box['fuente']).split('\n'); m = box['modo']
    def bloque(n):
        out = []; cur = None; k = -1
        for l in L:
            if l.startswith('```'):
                if cur is None: cur = []; k += 1
                else:
                    if k == n: return cur
                    cur = None
            elif cur is not None: cur.append(l)
    if m == 'cita': return '\n'.join(l[2:] if l.startswith('> ') else l[1:] for l in L if l.startswith('>'))
    if m == 'cerca': return '\n'.join(bloque(0))
    if m == 'stickers':
        b = [l for l in bloque(0) if not (len(l) > 4 and l[:2] in ('01','02','03','04','05','06','07','08') and l[2:4] == ' \u00b7')]
        return '\n'.join(b).replace('stickers 01 to 04', 'stickers 09 to 12')
    com = bloque(0); suj = bloque(1 if m == 'plan1' else 2)[1:]
    if m == 'plan1': com = [l[:-len('clock.')] + 'clock, balance scale.' if l.endswith('receipt, clock.') else l for l in com]
    return '\n'.join(com) + '\n\n' + '\n'.join(suj)

def esperados():
    ex = {f'pre-{b["id"]}': esperado(b) for p in D.PROMPTS for b in p['boxes']}
    for gi, (nom, items) in enumerate(B.frases()):
        ex[f'pre-T8g{gi}'] = '\n\n'.join(x for _, x in items)
        for n, x in items: ex[f'pre-T8-{n}'] = x
    return ex

# ---------- las pruebas: devuelven lista de fallas
def f_ascii(h):
    f = []
    if not all(ord(c) < 128 for c in h): f.append('no es ASCII')
    if 'const WEBP' in h: f.append('trae const WEBP')
    if not h.lstrip().startswith('<title>Lo que me preguntaste</title>'): f.append('el title no es el pedido')
    if re.search(r'<(html|head|body)\b', h): f.append('trae html/head/body (contrato del visor)')
    return f

def f_fuentes():
    f = []
    cards = [D.BV] + D.A + [D.PARTE_C]
    for c in cards:
        if not c['src']: f.append(f'{c["code"]}: sin fuente')
        for fi, q in c['src']:
            t = texto_de(fi)
            if not t: f.append(f'{c["code"]}: no pude leer {fi}')
            elif q.replace('**', '') not in t.replace('**', ''): f.append(f'{c["code"]}: frase no esta en {fi}: {q[:60]}')
    for p in D.PROMPTS:
        for b in p['boxes']:
            if not texto_de(b['fuente']): f.append(f'{p["code"]}: sin archivo {b["fuente"]}')
    return f

def f_pagina(pg, ancho):
    pg.set_viewport_size({'width': ancho, 'height': 800}); pg.goto('file://' + HTML); pg.wait_for_timeout(150)
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); pg.wait_for_timeout(100)
    return pg.evaluate("""(w)=>{const f=[];const de=document.documentElement;
      if(de.scrollWidth>w)f.push('scroll horizontal '+de.scrollWidth+'>'+w);
      document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>w+0.5||r.left<-0.5)&&!e.closest('pre')){f.push('fuera de pantalla: '+e.tagName+'.'+e.className+' '+Math.round(r.left)+'..'+Math.round(r.right));}});
      document.querySelectorAll('button,a,summary').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.height<43.9||r.width<43.9))f.push('chico: '+e.tagName+' '+(e.textContent||'').trim().slice(0,20)+' '+Math.round(r.width)+'x'+Math.round(r.height));});
      return f.slice(0,8);}""", ancho)

def f_copiar(ctx, pg, ex):
    f = []; pg.goto('file://' + HTML); pg.wait_for_timeout(150)
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    ids = pg.evaluate("[...document.querySelectorAll('.p-cp')].map(b=>b.getAttribute('data-pre'))")
    if len(ids) < 60: f.append(f'pocos botones Copiar: {len(ids)}')
    for i in ids:
        pg.evaluate("navigator.clipboard.writeText('x')")
        b = pg.locator(f'.p-cp[data-pre="{i}"]'); b.scroll_into_view_if_needed(); b.click(); pg.wait_for_timeout(60)
        got = pg.evaluate("navigator.clipboard.readText()"); shown = pg.evaluate(f"document.getElementById('{i}').textContent")
        if got != ex.get(i): f.append(f'{i}: lo copiado no es igual al archivo fuente ({len(got)} vs {len(ex.get(i) or "")})')
        if got != shown: f.append(f'{i}: lo copiado no es igual a lo que se ve')
    for i in ex:
        if i not in ids: f.append(f'{i}: sin boton Copiar')
    return f

def f_respaldo(pg, ex):
    # sin portapapeles: tiene que quedar seleccionado el prompt completo
    pg.goto('file://' + HTML); pg.evaluate("Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject(new Error('no'))},configurable:true})")
    f = []
    for i in ('pre-T7', 'pre-T1a', 'pre-T2'):
        pg.locator(f'.p-cp[data-pre="{i}"]').click(); pg.wait_for_timeout(120)
        sel = pg.evaluate("window.getSelection().toString()")
        if sel.replace('\r', '').strip() != ex[i].strip(): f.append(f'{i}: el respaldo no selecciono el texto completo ({len(sel)} vs {len(ex[i])})')
    return f

def f_cajas(pg):
    f = []; pg.goto('file://' + HTML); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(100)
    n = pg.locator('.p-nt').count()
    if n != len(D.A) + len(D.PROMPTS) + 3: f.append(f'cajas {n}, se esperaban {len(D.A) + len(D.PROMPTS) + 3}')
    pg.fill('#n-W35', 'Probando el IBAN'); pg.fill('#n-T7', 'dos lineas\nseguidas'); pg.wait_for_timeout(100)
    if 'W35 — Probando el IBAN' not in pg.input_value('#salida'): f.append('el resumen no trae W35')
    if 'T7 — dos lineas / seguidas' not in pg.input_value('#salida'): f.append('el resumen no une las lineas de T7')
    if pg.inner_text('#copiar') != 'Copiar mis comentarios (2)': f.append('el contador no dice (2): ' + pg.inner_text('#copiar'))
    pg.reload(); pg.wait_for_timeout(150)
    if pg.input_value('#n-W35') != 'Probando el IBAN': f.append('la caja W35 no volvio al recargar')
    if pg.inner_text('#copiar') != 'Copiar mis comentarios (2)': f.append('el contador no volvio al recargar')
    return f

# ---------- variantes rotas
def romper(h, como):
    if como == 'prompt': i = h.index('id="pre-T7"'); j = h.index('Homecoming', i); return h[:j] + 'Hom' + h[j + 6:]      # le falta un pedazo a T7
    if como == 'ancho': return h.replace('<main>', '<main><div style="width:700px;height:20px">x</div>', 1)
    if como == 'boton': return h.replace('<main>', '<style>.p-cp{min-height:20px!important;padding:0!important;line-height:1!important;width:30px!important}</style><main>', 1)
    if como == 'guardar': return h.replace('s.setItem(KEY', 's.setItem(KEY+"x"', 1)
    if como == 'ascii': return h.replace('<title>', '<title>á', 1)

def main():
    global HTML
    ok = True
    def informe(nombre, fallas, esperado_roto=False):
        nonlocal ok
        bien = (len(fallas) > 0) if esperado_roto else (len(fallas) == 0)
        if not bien: ok = False
        print(('OK  ' if bien else 'FALLA ') + nombre + ('' if bien else ' -> ' + '; '.join(map(str, fallas[:4]))))
    h = open(HTML, encoding='utf-8').read(); ex = esperados()
    informe('ascii/title/contrato', f_ascii(h)); informe('fuentes: cada frase esta en su archivo (y cada tarjeta tiene fuente)', f_fuentes())
    informe('ascii roto falla', f_ascii(romper(h, 'ascii')), True)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox']) if CHROME else p.chromium.launch(args=['--no-sandbox'])
        ctx = br.new_context(permissions=['clipboard-read', 'clipboard-write']); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        for w in (320, 360, 390):
            informe(f'sin desbordes y botones >= 44 a {w}', f_pagina(pg, w))
        informe('copiar: cada boton copia el texto del archivo (%d botones)' % len(ex), f_copiar(ctx, pg, ex))
        informe('respaldo: sin portapapeles queda seleccionado el prompt', f_respaldo(pg, ex))
        informe('cajas: guardan, cuentan y vuelven', f_cajas(pg))
        informe('sin errores de consola', errs)
        # variantes rotas: cada prueba tiene que fallar con su defecto
        for como, prueba in (('prompt', lambda q: f_copiar(ctx, q, ex)), ('ancho', lambda q: f_pagina(q, 320)), ('boton', lambda q: f_pagina(q, 390)), ('guardar', lambda q: f_cajas(q))):
            ruta = f'{SP}/lo-que-preguntaste/roto-{como}.html'; open(ruta, 'w', encoding='utf-8').write(romper(h, como))
            ok_html = HTML; HTML = ruta
            try: informe(f'variante rota «{como}» tiene que fallar', prueba(ctx.new_page()), True)
            finally: HTML = ok_html; os.remove(ruta)
        br.close()
    print('TODO BIEN' if ok else 'HAY FALLAS'); sys.exit(0 if ok else 1)
main()
