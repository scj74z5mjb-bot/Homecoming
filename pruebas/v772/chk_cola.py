# Copia de docs/investigacion/2026-10-17/bienvenida-app/chk_cola.py (rama de Diseño, 9e6e57a) para correrla sobre app/index.html (pruebas/v772test.py). Donde dice «la Q», en la app es la bienvenida.
# Comprueba la colita de la perrita (VIVA-17) en la Q con cielo, de día y de noche, con y sin «reducir movimiento», a 440 × 956, 390 × 844 y 320 × 568.
# Uso: python3 -I chk_cola.py ruta/a/index.html   (MOTOR=webkit para WebKit). Sale con 1 si algo falla.
# Mide: la imagen carga; el punto donde gira (transform-origin) cae dentro de la perrita, a la altura de su cadera (si la cola se corre, falla);
# con movimiento, una animación bzCola en la cola que se ve, de 11 s con 3 s de espera, que a mitad de la subida gira entre −12° y −18°
# y en reposo está en 0°; el punto de giro no se mueve al girar; con reducir movimiento, ninguna animación y la cola en 0°; sin errores de consola.
# No mide: si se ve bien (eso, en las capturas), Safari de iOS.
import sys, os, json, math
from playwright.sync_api import sync_playwright
url = 'file://' + os.path.abspath(sys.argv[1]); MOTOR = os.environ.get('MOTOR', 'chromium')
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'piezas-app.json'), encoding='utf-8'))['cola']
pico = next(g[0] for g in C['giro'] if g[1] == min(x[1] for x in C['giro']))
T_PICO = (C['espera_s'] + C['ciclo_s'] * pico / 100) * 1000
MIDE = """(n)=>{const s=document.querySelector('#view .onb-barrio'); if(!s) return {err:'sin bienvenida'};
 const capa=s.querySelector(n?'.bz-noche':'.bz-dia'), c=capa.querySelector('.bz-cola'), p=capa.querySelector('.bz-perro'); if(!c) return {err:'sin cola'};
 const g=getComputedStyle(c), o=g.transformOrigin.split(' ').map(parseFloat), m=new DOMMatrix(g.transform==='none'?undefined:g.transform);
 // el punto de giro en la pantalla: la caja sin girar (offset) pasada por la cámara
 const r0={x:c.offsetLeft,y:c.offsetTop}, pr={x:p.offsetLeft,y:p.offsetTop,w:p.offsetWidth,h:p.offsetHeight};
 const an=c.getAnimations().filter(a=>a.animationName==='bzCola');
 return {carga:c.complete&&c.naturalWidth>0, giro:Math.round(Math.atan2(m.b,m.a)*180/Math.PI*10)/10,
   piv:[r0.x+o[0],r0.y+o[1]], perro:[pr.x,pr.y,pr.w,pr.h], anims:an.length, dur:an[0]?an[0].effect.getTiming().duration:null, espera:an[0]?an[0].effect.getTiming().delay:null}}"""
fallas = []
with sync_playwright() as p:
    nav = p.webkit.launch() if MOTOR == 'webkit' else p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
    for W, H in ((440, 956), (390, 844), (320, 568)):
        for tema in ('light', 'dark'):
            for red in ('no-preference', 'reduce'):
                pg = nav.new_page(viewport={'width': W, 'height': H}, color_scheme=tema, reduced_motion=red); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.goto(url); pg.wait_for_timeout(2500)
                noche = tema == 'dark'; caso = f'{W}x{H} {"noche" if noche else "dia"} {"quieta" if red == "reduce" else "mueve"}'; mal = []
                pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=0})")
                a = pg.evaluate(MIDE, noche)
                if a.get('err'): mal.append(a['err'])
                else:
                    if not a['carga']: mal.append('la imagen no carga')
                    x, y, w, h = a['perro']; px, py = a['piv']
                    if not (x < px < x + w * .45 and y + h * .55 < py < y + h): mal.append(f'el giro cae fuera de la cadera {a["piv"]} perro {a["perro"]}')
                    if abs(a['giro']) > .5: mal.append(f'en reposo gira {a["giro"]}°')
                    if red == 'reduce':
                        if a['anims']: mal.append('se mueve con reducir movimiento')
                    else:
                        if a['anims'] != 1 or a['dur'] != C['ciclo_s'] * 1000 or a['espera'] != C['espera_s'] * 1000: mal.append(f'animación {a["anims"]} {a["dur"]} {a["espera"]}')
                        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={T_PICO}}})")
                        b = pg.evaluate(MIDE, noche)
                        if not (-18 <= b['giro'] <= -12): mal.append(f'arriba gira {b["giro"]}°')
                        if max(abs(b['piv'][0] - px), abs(b['piv'][1] - py)) > .5: mal.append('el punto de giro se movió')
                        a['arriba'] = b['giro']
                if errs: mal.append(f'errores {errs[:2]}')
                print(caso, 'BIEN' if not mal else 'FALLA', json.dumps(a))
                for m in mal: print('   ', m)
                if mal: fallas.append(caso)
                pg.close()
    nav.close()
print('fallas:', len(fallas)); sys.exit(1 if fallas else 0)
