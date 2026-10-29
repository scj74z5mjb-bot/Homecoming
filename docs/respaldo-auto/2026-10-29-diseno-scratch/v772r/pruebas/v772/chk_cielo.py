# Copia de docs/investigacion/2026-10-17/bienvenida-app/chk_cielo.py (rama de Diseño, 9e6e57a) para correrla sobre app/index.html (pruebas/v772test.py). Donde dice «la Q», en la app es la bienvenida.
# Comprueba lo del 19 oct (VIVA-17) en la Q con cielo: las casas quietas y lo que se mueve es el cielo, y el yigüirro pasa una vez por minuto, rápido.
# Wilmer, 19 oct: «el pájaro se ve como que flota… más movimiento natural» (21:34Z), «que el pájaro, solo pase cada minuto, no a cada rato» (21:35Z),
# «es mejor que se deje de mover las casas y lo que se vaya moviendo sea el cielo» (21:37Z).
# Uso: python3 -I chk_cielo.py ruta/a/index.html   (MOTOR=webkit para WebKit). Sale con 1 si algo falla.
# A 440 × 956, 390 × 844, 375 × 667, 360 × 780 y 320 × 568, de día y de noche, con movimiento:
#  - la cámara (.bz-camara) tiene el mismo transform a los 0, 10, 35 y 70 s (antes iba y venía en 70 s, o en 20 con el acercamiento) y no tiene animaciones;
#  - la escena se ve al centro: lo que sobra a la izquierda y a la derecha se aparta 2 px o menos (con o sin el acercamiento de 1,1);
#  - las nubes que se ven van y vienen 80 px del mundo de 1600 o más (piezas-app.json: 90; antes 30), medido en su transform a lo largo de su vuelta
#    (a 375, 360 y 320 la Q no muestra el cielo con nubes: ahí no hay nubes que medir y lo dice);
#  - de día, el yigüirro que vuela (el del grupo que se ve): a mitad de su pasada está en la pantalla; al terminar la pasada, no; un minuto después
#    vuelve a estar (ciclo de 60 s; antes 16). Medido en la página, cada 0,25 s: está en la pantalla 5 s o menos (antes 9), y cada 1 s entre el fin
#    de la pasada y el minuto no aparece otra vez (una vez por minuto);
#  - cada cuadro del aleteo dura 40 ms o menos (antes 50) y, en la página, al final de cada vuelta del aleteo se ve el último cuadro (alas cerradas);
#  - (20 oct) de día, el que vuela tiene en la página tantos cuadros como piezas-app.json (hoy 14), con los mismos archivos y en el mismo orden, y cada
#    archivo al lado de la página es idéntico byte por byte al de bienvenida-app/stk/. La Q del 19 oct (qc8, 12 + 1 cuadros) tiene que fallar.
# Copias rotas (romper_carro.py ave30 y sinalas; salidas/cielo-ave30.txt y cielo-sinalas.txt) tienen que fallar.
# No mide: si se ve natural (eso lo dice el ojo de Wil), Safari de iOS.
import sys, os, json, hashlib
from playwright.sync_api import sync_playwright
url = 'file://' + os.path.abspath(sys.argv[1]); MOTOR = os.environ.get('MOTOR', 'chromium')
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
AQUI = os.path.dirname(os.path.abspath(__file__)); PAG = os.path.dirname(os.path.abspath(sys.argv[1]))
ARTE = dict(l.split()[::-1] for l in open(os.path.join(AQUI, 'arte-md5.txt')) if l.strip())
md5 = lambda f: hashlib.md5(open(f, 'rb').read()).hexdigest() if os.path.exists(f) else None
I = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'piezas-app.json'), encoding='utf-8')); VU = I['vuelo']
DEMORA = 1.5   # cielo_q.py: bzVuela … 1.5s
MIDE = """()=>{const s=document.querySelector('#view .onb-barrio'); if(!s) return {err:'sin bienvenida'};
 const cam=s.querySelector('.bz-camara'), cr=cam.getBoundingClientRect(), er=s.querySelector('.bz-escena').getBoundingClientRect();
 const vis=e=>{for(let x=e;x&&x!==s;x=x.parentElement){const c=getComputedStyle(x);if(c.display==='none'||parseFloat(c.opacity)<.01)return false}return true};
 const nubes=[...s.querySelectorAll('.bz-nube')].filter(vis).map(n=>{const t=getComputedStyle(n).transform;return t==='none'?0:new DOMMatrix(t).e});
 const aves=[...s.querySelectorAll('.bz-vuelo')].filter(vis).map(v=>{const r=v.querySelector('.bz-ave').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]});
 const vv=[...s.querySelectorAll('.bz-vuelo')].filter(vis)[0], f1=vv?vv.querySelector('.bz-f1'):null, an=f1?f1.getAnimations()[0]:null;
 return {cam:getComputedStyle(cam).transform, camAnims:cam.getAnimations().length, cr:[cr.left,cr.right], er:[er.left,er.right,er.width], nubes, aves,
   escala:cr.width/1600, aleteo:an?an.effect.getComputedTiming().duration:null,
   cuadro:vv?[...vv.querySelectorAll('.bz-ave img')].findIndex(i=>parseFloat(getComputedStyle(i).opacity)>.5):-1, nimg:vv?vv.querySelectorAll('.bz-ave img').length:0,
   srcs:vv?[...vv.querySelectorAll('.bz-ave img')].map(i=>i.getAttribute('src')):[]}}"""
fallas = []
def en(pg, t):
    pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t * 1000}}})")
    return pg.evaluate(MIDE)
print('mide', sys.argv[1], MOTOR, 'vuelo', {k: VU[k] for k in ('pasada_s', 'ciclo_s', 'cuadro_ms')}, 'cuadros', len(VU['cuadros']))
with sync_playwright() as p:
    nav = p.webkit.launch() if MOTOR == 'webkit' else p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
    for W, H in ((440, 956), (390, 844), (375, 667), (360, 780), (320, 568)):
        for tema in ('light', 'dark'):
            pg = nav.new_page(viewport={'width': W, 'height': H}, color_scheme=tema); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.goto(url); pg.wait_for_timeout(2500)
            caso = f'{W}x{H} {"noche" if tema == "dark" else "dia"}'; mal = []; info = {}
            a = en(pg, 0)
            if a.get('err'): mal.append(a['err'])
            else:
                pide = [q['src'] for q in VU['cuadros']]; tiene = [os.path.basename(x) for x in a['srcs']]; info['cuadros'] = len(tiene)
                if tema == 'light' and tiene != pide: mal.append(f'el que vuela tiene {len(tiene)} cuadros en la página y piezas-app.json pide {len(pide)} (o en otro orden)')
                distintos = [n for n, x in zip(tiene, a['srcs']) if md5(os.path.join(PAG, x)) != ARTE.get(n)]   # v7.72 (app): contra arte-md5.txt (el stk/ de Diseño en 9e6e57a), no contra una carpeta stk/ al lado
                if distintos: mal.append(f'{len(distintos)} cuadros del que vuela no son los de bienvenida-app/stk/: {distintos[:3]}')
                cams = [en(pg, t)['cam'] for t in (0, 10, 35, 70)]; info['camara'] = cams[0]
                if len(set(cams)) != 1: mal.append(f'la cámara se mueve: {cams}')
                if a['camAnims']: mal.append(f'la cámara tiene {a["camAnims"]} animaciones')
                izq, der = a['cr'][0] - a['er'][0], a['er'][1] - a['cr'][1]; info['sobra'] = [round(izq, 1), round(der, 1)]
                if abs(izq - der) > 2: mal.append(f'la escena no queda al centro (sobra {izq:.1f} a la izquierda y {der:.1f} a la derecha)')
                # nubes: el recorrido en px del mundo de 1600, a lo largo de la vuelta más larga (2 × (38 + 4 × 9) s)
                xs = [en(pg, t)['nubes'] for t in range(0, 150, 3)]
                if not xs[0]: info['nubes_mundo'] = 'sin cielo a este tamaño (la Q no muestra las nubes; no se mide)'
                else:
                    rec = [(max(c) - min(c)) / 2 / a['escala'] for c in zip(*xs)]; info['nubes_mundo'] = [round(r) for r in rec]
                    if min(rec) < 80: mal.append(f'las nubes van y vienen poco: {[round(r) for r in rec]} px del mundo (pide 80 o más)')
                if tema == 'light':
                    dentro = lambda r: any(b[2] > 0 and b[0] < W for b in r)
                    m = DEMORA + VU['pasada_s'] / 2
                    v = {k: en(pg, t)['aves'] for k, t in (('mitad', m), ('fin', DEMORA + VU['pasada_s'] + .3), ('otra', m + 60))}
                    info['ave'] = {k: [[round(x) for x in b] for b in r] for k, r in v.items()}
                    if not v['mitad']: mal.append('no hay yigüirro que vuela visible')
                    elif not dentro(v['mitad']): mal.append('a mitad de la pasada el yigüirro no está en la pantalla')
                    if dentro(v['fin']): mal.append('al terminar la pasada el yigüirro sigue en la pantalla')
                    if v['mitad'] and not dentro(v['otra']): mal.append('un minuto después el yigüirro no vuelve a pasar')
                    ts = [DEMORA + k / 4 for k in range(48)]; en_p = [t for t in ts if dentro(en(pg, t)['aves'])]
                    dur = (en_p[-1] - en_p[0] + .25) if en_p else None; info['en_pantalla_s'] = dur
                    if dur is None or dur > 5: mal.append(f'en la pantalla {dur} s (pide 5 o menos)')
                    fin = (en_p[-1] if en_p else DEMORA + 5) + 1
                    otra = [t for t in range(int(fin) + 1, int(DEMORA + 59)) if dentro(en(pg, t)['aves'])]
                    if otra: mal.append(f'el yigüirro vuelve a pasar antes del minuto (a los {otra[0]} s; pide una vez por minuto)')
                    paso = a['aleteo'] / len(VU['orden']) if a['aleteo'] else None; info['cuadro_ms'] = paso
                    if not paso or paso > 40.5: mal.append(f'cada cuadro del aleteo dura {paso} ms (pide 40 o menos)')
                    if a['aleteo']:
                        u = en(pg, (a['aleteo'] - paso / 2) / 1000)   # medio cuadro antes de que termine la primera vuelta del aleteo
                        info['cuadro_final'] = [u['cuadro'], u['nimg']]
                        if u['cuadro'] != u['nimg'] - 1: mal.append(f'al final de la vuelta del aleteo se ve el cuadro {u["cuadro"] + 1 if u["cuadro"] >= 0 else "ninguno"} de {u["nimg"]}, no las alas cerradas')
            if errs: mal.append(f'errores {errs[:2]}')
            print(caso, 'BIEN' if not mal else 'FALLA', json.dumps(info))
            for x in mal: print('   ', x)
            if mal: fallas.append(caso)
            pg.close()
    nav.close()
print('fallas:', len(fallas)); sys.exit(1 if fallas else 0)
