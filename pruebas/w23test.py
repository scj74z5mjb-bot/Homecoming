#!/usr/bin/env python3
# W23 (Wilmer, 10 oct: «w23 se arregla ya»; spec «Para la v7.61», 14): el monto de «Tu plan» no lleva raya (ni fondo, ni subrayado) en el paso del recorrido de Deudas;
# sin la etiqueta «Esto pagás al mes» desde la v8 (6v8.29 b; antes forma D, spec 6l J), pase lo que pase con el valor guardado en localStorage 'homecoming.proto.resalte'.
# Prueba de la rama de Diseño (docs/investigacion/2026-10-10/w23-raya-recorrido/w23test.py), adaptada a la app (v7.61): sin parche (el cambio ya está en app/index.html).
#
#   python w23test.py                  prueba ../app (la de esta rama): sale 0 solo si pasa.
#   python w23test.py --app DIR        prueba esa carpeta app/ (o la que la contiene): sale 0 si pasa.
#   REF=<commit> python w23test.py     además saca app/ de ese commit y exige que FALLE (la prueba puede fallar): sale 0 solo si la de ahora pasa y la de REF falla.
#   CHROME=/ruta/chrome  SOLO=A (una sola forma)
#
# Cada caso: 6 estados de «homecoming.proto.resalte» (sin valor, A, B, C, D, E) x 320/390 x varias deudas / una sola. El estado «sin valor» es el de
# una persona que nunca tocó nada; A, B, C y E son los que dibujaban la raya, el fondo, el crecimiento o los carretes. No lee ni imprime nunca la linea const WEBP=.
import os, sys, subprocess, tempfile, shutil, json
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..'))
REF = os.environ.get('REF', '')
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
FORMAS = [os.environ['SOLO']] if os.environ.get('SOLO') else ['', 'A', 'B', 'C', 'D', 'E']
J = """()=>{
 const p=[], big=document.querySelector('#planHead .big')||document.querySelector('.card .big');
 if(!big)return {p:['no hay monto en «Tu plan»']};
 const ok=new Set(['big','tour-mark','rs-D']), raros=[...big.classList].filter(c=>!ok.has(c));
 if(raros.length)p.push('el monto lleva la clase '+raros.join(' '));
 for(const ps of ['::after','::before']){const s=getComputedStyle(big,ps);
  if(s.content!=='none'&&s.content!=='normal'&&s.position==='absolute')p.push('raya o fondo '+ps+' de '+s.height+' x '+Math.round(parseFloat(s.width))+' px');}
 const cs=getComputedStyle(big); if(/underline/.test(cs.textDecorationLine))p.push('subrayado');
 if(parseFloat(cs.borderBottomWidth)>0&&cs.borderBottomStyle!=='none')p.push('borde de abajo');
 const g=big.nextElementSibling, tag=g&&g.classList.contains('tour-tag')?g.textContent.replace(/\\s+/g,' ').trim():null;
 return {p:p, tag:tag, tags:document.querySelectorAll('#view .tour-tag').length, fs:big.style.fontSize, fs0:window.__w23fs0, paso:tourI, texto:big.textContent.trim()}}"""

def extraer(ref, destino):
    git = subprocess.run(['git', '-C', RAIZ, 'archive', ref, 'app'], capture_output=True)
    if git.returncode: sys.exit('no pude sacar app/ de %s: %s' % (ref, git.stderr.decode()[:200]))
    subprocess.run(['tar', '-x', '-C', destino], input=git.stdout, check=True)
    return os.path.join(destino, 'app')

def medir(app):
    # devuelve (casos, problemas): problemas = lista de (caso, [textos])
    casos = 0; mal = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        for forma in FORMAS:
            for W in (320, 390):
                for una in (False, True):
                    ctx = b.new_context(viewport={'width': W, 'height': 844}, device_scale_factor=1); pg = ctx.new_page(); errs = []
                    pg.on('pageerror', lambda e: errs.append(str(e)))
                    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                    if forma: pg.add_init_script("try{localStorage.setItem('homecoming.proto.resalte','%s')}catch(e){}" % forma)
                    pg.clock.set_fixed_time('2026-10-05T15:00:00')
                    pg.goto('file://' + os.path.join(app, 'index.html')); pg.wait_for_timeout(400)
                    pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save();applyTheme();tab='debts';render()")
                    if una: pg.evaluate("S.debts=S.debts.slice(0,1);save();render()")
                    pg.wait_for_timeout(400); pg.evaluate("(()=>{const b=document.querySelector('#planHead .big')||document.querySelector('.card .big');window.__w23fs0=b?b.style.fontSize:null;startTour('debts',0)})()"); pg.wait_for_timeout(1500)
                    r = pg.evaluate(J); casos += 1
                    nom = 'resalte=%s, %d px, %s' % (forma or '(sin valor)', W, 'una deuda' if una else 'varias deudas')
                    pr = list(r['p'])
                    if r.get('paso') != 0: pr.append('el recorrido no esta en el paso 1 (esta en %s)' % r.get('paso'))
                    if not str(r.get('texto', '')).startswith('₡'): pr.append('el monto no se ve: %r' % r.get('texto'))
                    # v8, spec 6v8.29 (b) (Wil 16 nov 23:07:26Z): sin el globo «Esto pagás / al mes»; el número vuelve a su tamaño (antes: la etiqueta D, 6l J).
                    # La regla de W23 (sin raya, fondo ni subrayado) sigue igual. Con 8b298021 (el globo todavía sale) falla.
                    if r.get('tag') is not None or r.get('tags'): pr.append('sale el globo «Esto pagás / al mes»: %r' % r.get('tag'))
                    if r.get('fs') != r.get('fs0'): pr.append('el número cambia de tamaño con el recorrido: %s antes, %s en el paso' % (r.get('fs0') or '(sin)', r.get('fs') or '(sin)'))
                    if errs: pr.append('consola: %s' % errs[:1])
                    if pr: mal.append((nom, pr))
                    ctx.close()
        b.close()
    return casos, mal

def informar(titulo, casos, mal):
    print('--- %s: %d casos, %d con problema' % (titulo, casos, len(mal)))
    for nom, pr in mal[:8]: print('   FALLA %s -> %s' % (nom, '; '.join(pr)[:170]))
    if len(mal) > 8: print('   ... y %d casos mas' % (len(mal) - 8))
    return not mal

def main():
    if '--app' in sys.argv:
        app = os.path.abspath(sys.argv[sys.argv.index('--app') + 1])
        if os.path.isdir(os.path.join(app, 'app')): app = os.path.join(app, 'app')
    else:
        app = os.path.join(RAIZ, 'app')
    ahora = informar(app, *medir(app)); antes_falla = True
    if REF:
        d = tempfile.mkdtemp(prefix='w23-')
        try: antes_falla = not informar('REF ' + REF + ' (tiene que fallar)', *medir(extraer(REF, d)))
        finally: shutil.rmtree(d, ignore_errors=True)
    ok = ahora and antes_falla
    print('RESULTADO:', 'pasa' + (' (y la de REF falla, como debe)' if REF else '') if ok else 'FALLA: ahora %s%s' % ('pasa' if ahora else 'falla', (', REF %s' % ('falla' if antes_falla else 'pasa (la prueba no puede fallar)')) if REF else ''))
    sys.exit(0 if ok else 1)
main()
