# Mide la bienvenida de la Q con nubes, yigüirros y luces (cielo_q.py) como la vería la app: sin la barra de la maqueta.
# Uso: python3 -I medir.py ruta/a/index.html [carpeta-de-capturas]
# Sale con 1 si algo falla. Tamaños: los seis de siempre, 440 × 956 (iPhone 17 Pro Max) y dos bajos como Safari con sus barras.
# Por tamaño, de día y de noche, con y sin «reducir movimiento»:
#  - sin scroll de lado; sin errores; todas las imágenes de la escena cargan; ninguna capa que pinte el código (ventanas-brillo, estrellas-*.png);
#  - un solo grupo: con cielo, con el del techo o con el del antepecho; y que cuadre con la cuenta (f contra los umbrales);
#  - ningún yigüirro visible (posado, en el cable o volando, en toda su pasada) ni el perro se corta arriba ni abajo de la escena;
#  - de noche, las luces se encienden al entrar (apagadas a 0,5 s, prendidas a los 2,6 s) y con «reducir movimiento» están prendidas desde el principio;
#  - «Empezar» se ve entero.
# No mide: Safari ni WebKit, el iPhone, el visor de claude.ai, si el arte se ve bien (eso se mira en las capturas).
import sys, json, os
from playwright.sync_api import sync_playwright
url = 'file://' + os.path.abspath(sys.argv[1])
OUT = sys.argv[2] if len(sys.argv) > 2 else None
TAM = [(320, 568), (360, 740), (375, 667), (390, 844), (430, 932), (440, 956), (440, 830), (390, 664)]
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
MIDE = r"""(()=>{
 const s=document.querySelector('#view .onb-barrio'); if(!s) return {err:'sin bienvenida'};
 const noche=!document.documentElement.classList.contains('light') && document.documentElement.dataset.theme!=='light';
 const capa=s.querySelector(noche?'.bz-noche':'.bz-dia'), esc=s.querySelector('.bz-escena').getBoundingClientRect();
 const g=['bz-cielo','bz-techo','bz-antepecho'].filter(c=>s.classList.contains(c));
 const vis=e=>getComputedStyle(e).display!=='none' && e.getClientRects().length>0;
 const cortes=[];
 capa.querySelectorAll('img.bz-pz:not(.bz-nube),img.bz-perro').forEach(e=>{ if(!vis(e)) return; const r=e.getBoundingClientRect();
   if(r.right<esc.left||r.left>esc.right) return; // fuera de lado: la cámara lo trae después
   if(r.top<esc.top-0.5||r.bottom>esc.bottom+0.5) cortes.push({src:e.src.split('/').pop(),top:+(r.top-esc.top).toFixed(1),bottom:+(esc.bottom-r.bottom).toFixed(1)}); });
 const nubes=[...capa.querySelectorAll('img.bz-nube')].filter(vis).map(e=>+(e.getBoundingClientRect().top-esc.top).toFixed(1));
 const visibles=[...capa.querySelectorAll('.bz-pz,.bz-vuelo')].filter(vis).map(e=>(e.className.match(/bz-g-\w+/)||[''])[0]+':'+(e.src?e.src.split('/').pop():'vuelo'));
 const imgs=[...s.querySelectorAll('.bz-escena img')], rotas=imgs.filter(i=>!(i.complete&&i.naturalWidth)).map(i=>i.src.split('/').pop());
 const pintadas=imgs.filter(i=>/ventanas-brillo|estrellas-[ab]\.png/.test(i.src)).length;
 const b=document.querySelector('#view [data-action=onb-next]').getBoundingClientRect();
 const luces=capa.querySelector('.bz-luces');
 return {f:+getComputedStyle(s).getPropertyValue('--bz-f'),grupos:g,kb:s.classList.contains('bz-kb'),arriba:s.classList.contains('bz-arriba'),E:s.style.getPropertyValue('--bz-alto'),C:s.style.getPropertyValue('--bz-cam'),
   cortes,nubes,visibles,rotas,pintadas,luces:luces?+getComputedStyle(luces).opacity:null,
   boton:b.bottom<=innerHeight+0.5&&b.top>=0, sw:document.documentElement.scrollWidth, cw:document.documentElement.clientWidth};})()"""
# el que vuela: se pausa todo y se recorre su pasada cada 200 ms; los 4 cuadros juntos (el peor caso) no se salen de la escena mientras está a la vista
VUELO = r"""(()=>{
 const s=document.querySelector('#view .onb-barrio'), noche=!document.documentElement.classList.contains('light') && document.documentElement.dataset.theme!=='light';
 const capa=s.querySelector(noche?'.bz-noche':'.bz-dia'), esc=s.querySelector('.bz-escena').getBoundingClientRect(), out=[];
 document.getAnimations().forEach(a=>a.pause());
 capa.querySelectorAll('.bz-vuelo').forEach(v=>{ if(getComputedStyle(v).display==='none') return;
   const an=v.getAnimations().find(a=>a.animationName==='bzVuela'); const pasos=an?80:1; let peor=null, vistos=0;
   for(let i=0;i<pasos;i++){ if(an) an.currentTime=i*200;
     let t=1e9,bt=-1e9,l=1e9,r=-1e9; v.querySelectorAll('img').forEach(im=>{const q=im.getBoundingClientRect();t=Math.min(t,q.top);bt=Math.max(bt,q.bottom);l=Math.min(l,q.left);r=Math.max(r,q.right);});
     if(r<esc.left||l>esc.right) continue; vistos++;
     const m=Math.min(t-esc.top,esc.bottom-bt); if(peor===null||m<peor) peor=m; }
   out.push({clase:v.className,vistos,margen:peor===null?null:+peor.toFixed(1)}); });
 return out;})()"""
fallas = []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
    for w, h in TAM:
        for tema in ('light', 'dark'):
            for rm in ('no-preference', 'reduce'):
                pg = br.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2, color_scheme=tema, reduced_motion=rm)
                errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.goto(url)
                pg.add_style_tag(content='#mqBar{display:none!important}')  # sin la barra de la maqueta, como en la app; la escena se vuelve a medir
                pg.evaluate("dispatchEvent(new Event('resize'))")
                pg.wait_for_timeout(500)
                temprano = pg.evaluate(MIDE)
                pg.wait_for_timeout(2100)
                m = pg.evaluate(MIDE)
                caso = f'{w}x{h} {tema} {"quieta" if rm == "reduce" else "mueve"}'
                mal = []
                if m.get('err'): mal.append(m['err'])
                else:
                    if m['sw'] > m['cw']: mal.append(f"scroll de lado {m['sw']}>{m['cw']}")
                    if errs: mal.append(f'errores {errs[:2]}')
                    if m['rotas']: mal.append(f"imágenes rotas {m['rotas']}")
                    if m['pintadas']: mal.append('capas que pinta el código')
                    if len(m['grupos']) != 1: mal.append(f"grupos {m['grupos']}")
                    if m['cortes']: mal.append(f"yigüirros cortados {m['cortes']}")
                    if not m['boton']: mal.append('«Empezar» no se ve entero')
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
                print(caso, 'BIEN' if not mal else 'FALLA', json.dumps({k: m.get(k) for k in ('f', 'grupos', 'kb', 'arriba', 'E', 'C', 'nubes', 'visibles', 'vuelo')}, ensure_ascii=False))
                for x in mal: print('   ', x)
                if mal: fallas.append((caso, mal))
                pg.close()
    br.close()
print('fallas:', len(fallas))
sys.exit(1 if fallas else 0)
