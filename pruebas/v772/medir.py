# Copia de docs/investigacion/2026-10-17/bienvenida-app/medir.py (rama de Diseño, 9e6e57a) para correrla sobre app/index.html (pruebas/v772test.py). Donde dice «la Q», en la app es la bienvenida.
# Mide la bienvenida de la Q con nubes, yigüirros y luces (cielo_q.py) como la vería la app: sin la barra de la maqueta.
# Uso: python3 -I medir.py ruta/a/index.html [carpeta-de-capturas]      MOTOR=webkit para correrla en WebKit (Linux); CHROME=… para otro Chromium
# Sale con 1 si algo falla. Tamaños: los seis de siempre, 440 × 956 (iPhone 17 Pro Max), las alturas reales instaladas (sin las áreas seguras:
# iPhone 13 390 × 763, 17 Pro Max 440 × 860, aprox.), bajas como Safari con barras, y el teléfono acostado.
# Por tamaño, de día y de noche, con y sin «reducir movimiento»:
#  - sin scroll de lado; sin errores; todas las imágenes de la escena cargan; ninguna capa que pinte el código (ventanas-brillo, estrellas-*.png);
#  - el grupo (cielo, techo o antepecho) y bz-arriba son los que da la cuenta, hecha aquí con los umbrales de piezas-app.json y el alto y la cámara que mide la página;
#  - ningún yigüirro visible (posado, en el cable o volando, en toda su pasada) ni el perro se corta arriba ni abajo de la escena; de cada nube se ve al menos la mitad;
#  - sin saltos cuando arrancan las nubes y el que vuela (las nubes no se corren entre 1,3 y 1,9 s; el que vuela sigue fuera a los 1,9 s);
#  - de noche, las luces se encienden al entrar (apagadas a 0,5 s, prendidas a los 2,6 s) y con «reducir movimiento» están prendidas desde el principio;
#  - «Empezar» se ve entero.
# Aparte, con un servidor local que demora 2,5 s la escena de noche: las luces no se prenden antes de que se vea la escena.
# No mide: Safari ni el iPhone, el visor de claude.ai, si el arte se ve bien (eso se mira en las capturas).
import sys, json, os, time, threading, functools, http.server
from playwright.sync_api import sync_playwright
url = 'file://' + os.path.abspath(sys.argv[1])
OUT = sys.argv[2] if len(sys.argv) > 2 else None
MOTOR = os.environ.get('MOTOR', 'chromium')
TAM = [(320, 568), (360, 740), (375, 667), (390, 844), (430, 932), (440, 956),
       (390, 763), (440, 860), (440, 830), (390, 664), (430, 660), (414, 640), (844, 390), (667, 375)]
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
U = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'piezas-app.json'), encoding='utf-8'))['umbral']
UC, UT = U['cielo'] - .01, U['techo'] - .01
MIDE = r"""(()=>{
 const s=document.querySelector('#view .onb-barrio'); if(!s) return {err:'sin bienvenida'};
 const noche=!document.documentElement.classList.contains('light') && document.documentElement.dataset.theme!=='light';
 const capa=s.querySelector(noche?'.bz-noche':'.bz-dia'), esc=s.querySelector('.bz-escena').getBoundingClientRect();
 const g=['bz-cielo','bz-techo','bz-antepecho'].filter(c=>s.classList.contains(c));
 const vis=e=>getComputedStyle(e).display!=='none' && e.getClientRects().length>0;
 const cortes=[];
 capa.querySelectorAll('img.bz-pz:not(.bz-nube),img.bz-perro').forEach(e=>{ if(!vis(e)) return; const r=e.getBoundingClientRect();
   if(r.top<esc.top-0.5||r.bottom>esc.bottom+0.5) cortes.push({src:e.src.split('/').pop(),top:+(r.top-esc.top).toFixed(1),bottom:+(esc.bottom-r.bottom).toFixed(1)}); });
 const nubes=[...capa.querySelectorAll('img.bz-nube')].filter(vis).map(e=>{const r=e.getBoundingClientRect();return {x:+r.left.toFixed(1),visto:+((Math.min(r.bottom,esc.bottom)-Math.max(r.top,esc.top))/r.height).toFixed(2)}});
 const vuelos=[...capa.querySelectorAll('.bz-vuelo')].filter(vis).map(v=>{let l=1e9,r=-1e9;v.querySelectorAll('img').forEach(i=>{const q=i.getBoundingClientRect();l=Math.min(l,q.left);r=Math.max(r,q.right)});return {fuera:r<esc.left||l>esc.right,l:+(l-esc.left).toFixed(1)}});
 const visibles=[...capa.querySelectorAll('.bz-pz,.bz-vuelo')].filter(vis).map(e=>(e.className.match(/bz-g-\w+/)||[''])[0]+':'+(e.src?e.src.split('/').pop().replace('barrio-',''):'vuelo'));
 const imgs=[...s.querySelectorAll('.bz-escena img')], rotas=imgs.filter(i=>!(i.complete&&i.naturalWidth)).map(i=>i.src.split('/').pop());
 const pintadas=imgs.filter(i=>/ventanas-brillo|estrellas-[ab]\.png/.test(i.src)).length;
 const b=document.querySelector('#view [data-action=onb-next]').getBoundingClientRect();
 const luces=capa.querySelector('.bz-luces');
 return {f:+getComputedStyle(s).getPropertyValue('--bz-f'),grupos:g,kb:s.classList.contains('bz-kb'),arriba:s.classList.contains('bz-arriba'),a:typeof BZU==='object'?BZU.a:null,
   E:parseFloat(s.style.getPropertyValue('--bz-alto')),C:parseFloat(s.style.getPropertyValue('--bz-cam')),
   cortes,nubes,vuelos,visibles,rotas,pintadas,luces:luces?+getComputedStyle(luces).opacity:null,
   boton:b.bottom<=innerHeight+0.5&&b.top>=0, sw:document.documentElement.scrollWidth, cw:document.documentElement.clientWidth};})()"""
# el que vuela: se pausa todo y se recorre su pasada cada 200 ms; los 4 cuadros juntos (el peor caso) no se salen de la escena mientras está a la vista
VUELO = r"""(()=>{
 const s=document.querySelector('#view .onb-barrio'), noche=!document.documentElement.classList.contains('light') && document.documentElement.dataset.theme!=='light';
 const capa=s.querySelector(noche?'.bz-noche':'.bz-dia'), esc=s.querySelector('.bz-escena').getBoundingClientRect(), out=[];
 document.getAnimations().forEach(a=>a.pause());
 capa.querySelectorAll('.bz-vuelo').forEach(v=>{ if(getComputedStyle(v).display==='none') return;
   const an=v.getAnimations().find(a=>a.animationName==='bzVuela'); const pasos=an?90:1; let peor=null, vistos=0;
   for(let i=0;i<pasos;i++){ if(an) an.currentTime=i*200;
     let t=1e9,bt=-1e9,l=1e9,r=-1e9; v.querySelectorAll('img').forEach(im=>{const q=im.getBoundingClientRect();t=Math.min(t,q.top);bt=Math.max(bt,q.bottom);l=Math.min(l,q.left);r=Math.max(r,q.right);});
     if(r<esc.left||l>esc.right) continue; vistos++;
     const m=Math.min(t-esc.top,esc.bottom-bt); if(peor===null||m<peor) peor=m; }
   out.push({clase:v.className,vistos,margen:peor===null?null:+peor.toFixed(1)}); });
 return out;})()"""
def espera(m, rm):
    # la cuenta, hecha aquí: f y bz-arriba con el alto (E) y la cámara (C) que puso la página
    E, C = m['E'], m['C']
    zoom = m['kb'] and rm == 'no-preference'
    g = lambda x: 0 if x <= UC else (1 if x <= UT else 2)
    fr, fa = (C - E) / (1.1 * C), 1 - E / (1.1 * C)   # recortando abajo (bz-arriba) o arriba (la Q)
    arriba = bool(m['a']) and zoom and (g(fr) < g(fa) if m['a'] == 2 else fr <= UC)
    f = max(0, ((C - E) / (1.1 * C) if arriba else 1 - E / (1.1 * C)) if zoom else (C - E) / C)
    return f, arriba, 'bz-cielo' if f <= UC else ('bz-techo' if f <= UT else 'bz-antepecho')
fallas = []
def lanzar(p):
    return p.webkit.launch() if MOTOR == 'webkit' else p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
with sync_playwright() as p:
    br = lanzar(p)
    for w, h in TAM:
        for tema in ('light', 'dark'):
            for rm in ('no-preference', 'reduce'):
                pg = br.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2, color_scheme=tema, reduced_motion=rm)
                errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.goto(url)
                t0 = time.time()
                pg.add_style_tag(content='#mqBar{display:none!important}')  # sin la barra de la maqueta, como en la app; la escena se vuelve a medir
                pg.evaluate("dispatchEvent(new Event('resize'))")
                def a(seg):
                    pg.wait_for_timeout(max(0, int((seg - (time.time() - t0)) * 1000)))
                    return pg.evaluate(MIDE)
                temprano = a(.5); m13 = a(1.3); m19 = a(1.9); m = a(2.6)
                caso = f'{w}x{h} {tema} {"quieta" if rm == "reduce" else "mueve"}'
                mal = []
                if m.get('err'): mal.append(m['err'])
                else:
                    if m['sw'] > m['cw']: mal.append(f"scroll de lado {m['sw']}>{m['cw']}")
                    if errs: mal.append(f'errores {errs[:2]}')
                    if m['rotas']: mal.append(f"imágenes rotas {m['rotas']}")
                    if m['pintadas']: mal.append('capas que pinta el código')
                    fe, ae, ge = espera(m, rm)
                    m['espera'] = [round(fe, 4), ae, ge]
                    if m['grupos'] != [ge]: mal.append(f"grupo {m['grupos']} y la cuenta da {ge} (f {fe:.4f})")
                    if m['arriba'] != ae: mal.append(f"bz-arriba {m['arriba']} y la cuenta da {ae}")
                    if abs(m['f'] - fe) > .002: mal.append(f"f de la página {m['f']} y la cuenta da {fe:.4f}")
                    if m['cortes']: mal.append(f"cortados {m['cortes']}")
                    for n in m['nubes']:
                        if n['visto'] < .5: mal.append(f"nube vista solo {n['visto']}")
                    if not m['boton']: mal.append('«Empezar» no se ve entero')
                    if rm == 'no-preference' and not m19.get('err'):
                        for x, y in zip(m13['nubes'], m19['nubes']):
                            if abs(x['x'] - y['x']) > 1.5: mal.append(f"nube que salta {x['x']}→{y['x']}"); break
                        for v in m19['vuelos']:
                            if not v['fuera']: mal.append(f"el que vuela aparece en medio a los 1,9 s ({v['l']})")
                    if tema == 'dark':
                        if m['luces'] is None or m['luces'] < .99: mal.append(f"luces apagadas al final ({m['luces']})")
                        if rm == 'no-preference' and not (temprano['luces'] is not None and temprano['luces'] < .1): mal.append(f"las luces no se encienden al entrar (a 0,5 s: {temprano['luces']})")
                        if rm == 'reduce' and not (temprano['luces'] is not None and temprano['luces'] > .99): mal.append(f"con reducir movimiento las luces no están prendidas ({temprano['luces']})")
                    vu = pg.evaluate(VUELO)
                    for v in vu:
                        if v['margen'] is not None and v['margen'] < -0.5: mal.append(f"el que vuela se corta ({v})")
                    m['vuelo'] = vu
                if OUT and rm == 'no-preference' and not mal:
                    os.makedirs(OUT, exist_ok=True)
                    pg.screenshot(path=f'{OUT}/{w}x{h}-{"dia" if tema == "light" else "noche"}.png')
                print(caso, 'BIEN' if not mal else 'FALLA', json.dumps({k: m.get(k) for k in ('f', 'espera', 'grupos', 'kb', 'arriba', 'E', 'C', 'visibles', 'vuelo')}, ensure_ascii=False))
                for x in mal: print('   ', x)
                if mal: fallas.append((caso, mal))
                pg.close()
    # carga lenta: un servidor local que demora 2,5 s la escena de noche (la primera apertura es la única en que las luces se encienden)
    d = os.path.dirname(os.path.abspath(sys.argv[1]))
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=d)
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    pg = br.new_page(viewport={'width': 440, 'height': 956}, color_scheme='dark')
    def lento(route):
        if 'barrio-escena-noche' in route.request.url: time.sleep(2.5)
        route.continue_()
    pg.route('**/stk/**', lento)
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/{os.path.basename(sys.argv[1])}', wait_until='commit')
    J = """(()=>{const s=document.querySelector('#view .onb-barrio');if(!s)return null;const l=s.querySelector('.bz-noche .bz-luces'),c=s.querySelector('.bz-cuadro');
      return {cuadro:+getComputedStyle(c).opacity,luces:l?+getComputedStyle(l).opacity:null}})()"""
    antes, fin = [], None
    for i in range(70):
        try: r = pg.evaluate(J)
        except Exception: r = None
        if r and r['luces'] is not None:
            if r['cuadro'] > .5 and not antes: antes.append(r)
            fin = r
        pg.wait_for_timeout(100)
    mal = []
    if not antes: mal.append('la escena no apareció')
    elif antes[0]['luces'] > .1: mal.append(f"con la escena lenta, las luces ya estaban prendidas cuando apareció ({antes[0]})")
    if not fin or fin['luces'] < .99: mal.append(f'con la escena lenta, las luces no terminan prendidas ({fin})')
    print('carga lenta 440x956 dark', 'BIEN' if not mal else 'FALLA', antes[:1], fin)
    for x in mal: print('   ', x)
    if mal: fallas.append(('lenta', mal))
    srv.shutdown()
    br.close()
print('fallas:', len(fallas))
sys.exit(1 if fallas else 0)
