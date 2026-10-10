#!/usr/bin/env python3
# W23 (Wilmer, 10 oct: «w23 se arregla ya»): el monto de «Tu plan» no lleva raya (ni fondo, ni subrayado) en el paso del recorrido de Deudas;
# solo la etiqueta «Esto pagás al mes» (forma D, spec 6l J).
#
#   python w23test.py                  extrae app/ de la rama de hoy (REF), la prueba tal cual («hoy») y con index.html.patch («con parche»).
#                                      Sale 0 solo si «hoy» FALLA (la prueba puede fallar) y «con parche» PASA.
#   python w23test.py --app DIR        prueba solo esa carpeta app/ (por ejemplo la rama de la app ya con el parche): sale 0 si pasa.
#   REF=origin/proto/v760  CHROME=/ruta/chrome  SOLO=A (una sola forma)
#
# Cada caso: 6 estados de «homecoming.proto.resalte» (sin valor, A, B, C, D, E) x 320/390 x varias deudas / una sola. El estado «sin valor» es el de
# una persona que nunca tocó nada; A, B, C y E son los que dibujan la raya, el fondo, el crecimiento o los carretes (en la v7.57, A era el de siempre).
# No lee ni imprime nunca la linea const WEBP=.
import os, sys, subprocess, tempfile, shutil, json
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '../../../..'))
REF = os.environ.get('REF', 'origin/proto/v760')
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
 return {p:p, tag:tag, paso:tourI, texto:big.textContent.trim()}}"""

def extraer(ref, destino):
    git = subprocess.run(['git', '-C', RAIZ, 'archive', ref, 'app'], capture_output=True)
    if git.returncode: sys.exit('no pude sacar app/ de %s: %s' % (ref, git.stderr.decode()[:200]))
    subprocess.run(['tar', '-x', '-C', destino], input=git.stdout, check=True)
    return os.path.join(destino, 'app')

def con_parche(app, destino):
    copia = os.path.join(destino, 'app-parche'); shutil.copytree(app, copia)
    r = subprocess.run(['patch', '--no-backup-if-mismatch', '-s', os.path.join(copia, 'index.html'), os.path.join(AQUI, 'index.html.patch')], capture_output=True, text=True)
    if r.returncode: sys.exit('el parche no se aplica: %s' % (r.stdout + r.stderr)[:300])
    return copia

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
                    pg.wait_for_timeout(400); pg.evaluate("startTour('debts',0)"); pg.wait_for_timeout(1500)
                    r = pg.evaluate(J); casos += 1
                    nom = 'resalte=%s, %d px, %s' % (forma or '(sin valor)', W, 'una deuda' if una else 'varias deudas')
                    pr = list(r['p'])
                    if r.get('paso') != 0: pr.append('el recorrido no esta en el paso 1 (esta en %s)' % r.get('paso'))
                    if not str(r.get('texto', '')).startswith('₡'): pr.append('el monto no se ve: %r' % r.get('texto'))
                    if r.get('tag') != 'Esto pagás al mes': pr.append('falta la etiqueta D: %r' % r.get('tag'))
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
        ok = informar(app, *medir(app)); print('RESULTADO:', 'pasa' if ok else 'FALLA'); sys.exit(0 if ok else 1)
    d = tempfile.mkdtemp(prefix='w23-')
    try:
        app = extraer(REF, d); sw = open(os.path.join(app, 'sw.js'), encoding='utf-8').read()
        print('version:', REF, [l for l in sw.split('\n') if l.startswith('const CACHE')][0])
        hoy = informar('hoy (sin parche)', *medir(app))
        par = informar('con index.html.patch', *medir(con_parche(app, d)))
    finally: shutil.rmtree(d, ignore_errors=True)
    bien = (not hoy) and par
    print('RESULTADO:', 'la prueba falla con la version de hoy y pasa con el parche' if bien else 'MAL: hoy %s, con parche %s (se esperaba: hoy falla, con parche pasa)' % ('pasa' if hoy else 'falla', 'pasa' if par else 'falla'))
    sys.exit(0 if bien else 1)
main()
