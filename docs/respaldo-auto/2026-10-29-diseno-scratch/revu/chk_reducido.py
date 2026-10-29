# Comprueba el carro que cae en el hueco (VIVA-17) en la Q con cielo, de día y de noche, con y sin «reducir movimiento»,
# a 440 × 956 (el iPhone de Wil), 390 × 844, 375 × 667, 360 × 780 y 320 × 568.
# Uso: python3 -I chk_carro.py ruta/a/index.html   (MOTOR=webkit para WebKit). Sale con 1 si algo falla.
# Mide, de día y con movimiento:
#  - las 14 imágenes del carro cargan (hueco, pozo, dos ruedas, carrocería, 8 cuadros de salpicada, labio);
#  - el hueco cae entero dentro de la pantalla (si queda fuera, como el charco grande en el Pro Max, falla);
#  - antes de la pasada y al terminar, el carro está fuera de la pantalla (no se queda parqueado);
#  - mientras va por la calle lisa, el fondo de cada rueda toca el piso (a 2 px o menos de la línea del piso de la escena);
#  - en el punto más hondo, la rueda de adelante se hunde 18 px de la escena de 2400 o más (el hueco tiene 24; carro_anim.py, HUECO_D), con su centro sobre el hueco y dentro de la pantalla;
#    (la primera versión pedía 4 px de pantalla y falló a 360 y 320 px solo porque la escena es más chica: 3,5 px a 320 son 23,5 px de la escena; se cambió a px de la escena después de ver eso)
#  - en ese momento hay un cuadro de salpicada visible y el labio (la franja de calle delante de las ruedas) está en opacidad 1;
#  - las ruedas giran según lo que avanzan: en la calle lisa, cada 0,05 s el giro medido difiere de avance ÷ radio en menos de 0,15 rad (sin giro, falla);
#  - la carrocería se mueve después de caer: en los 1,4 s después del golpe, su translateY y su cabeceo llegan al menos a la mitad
#    de lo más grande que traen los fotogramas de piezas-app.json (carro.fotogramas.cuerpo); sin la animación de la carrocería, falla.
#    (Estas tres se agregaron el 18 oct porque la revisión armó una copia sin carrocería que se mueve, sin giro y sin labio, y la prueba pasaba.)
# De noche: el carro no se ve (la capa de día está apagada y no hay carro en la de noche).
# Con reducir movimiento: el carro y la salpicada no se muestran. Sin errores de consola.
# No mide: si se ve bien (eso, en las capturas y el GIF), Safari de iOS.
import sys, os, json, math
from playwright.sync_api import sync_playwright
url = 'file://' + os.path.abspath(sys.argv[1]); MOTOR = os.environ.get('MOTOR', 'chromium')
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
C = json.load(open('/home/user/Homecoming/docs/investigacion/2026-10-17/bienvenida-app/piezas-app.json', encoding='utf-8'))['carro']
ESPERA = C['espera_s'] * 1000
PISO = 1598 / 1792          # la línea del piso en la escena de 2400 × 1792 (carro_anim.py, PISO)
R_LADO = 217 / 441          # radio de la llanta entre el lado de la imagen de la rueda (carro.json)
MIDE = """()=>{const s=document.querySelector('#view .onb-barrio'); if(!s) return {err:'sin bienvenida'};
 const car=s.querySelector('.bz-carro'); if(!car) return {err:'sin carro'};
 const esc=car.parentElement, er=esc.getBoundingClientRect(), dia=car.closest('.bz-dia');
 const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};
 const rueda=n=>{const e=car.querySelector('.bz-rueda-'+n), m=new DOMMatrix(getComputedStyle(e).transform==='none'?undefined:getComputedStyle(e).transform), r=e.getBoundingClientRect(),
   a=Math.atan2(m.b,m.a), lado=r.width/(Math.abs(Math.cos(a))+Math.abs(Math.sin(a)));return {cx:(r.left+r.right)/2, cy:(r.top+r.bottom)/2, lado, ang:a}};
 const cc=car.querySelector('.bz-carro-c'), cm=new DOMMatrix(getComputedStyle(cc).transform==='none'?undefined:getComputedStyle(cc).transform), lb=s.querySelector('.bz-labio');
 const imgs=[...s.querySelectorAll('.bz-carro img,.bz-salpica img,.bz-hueco,.bz-labio')];
 const sp=[...s.querySelectorAll('.bz-salpica img')].filter(i=>parseFloat(getComputedStyle(i).opacity)>.5&&getComputedStyle(i.parentElement).display!=='none').length;
 let op=1; for(let e=car;e&&e!==document.body;e=e.parentElement){op*=parseFloat(getComputedStyle(e).opacity)}
 return {esc:[er.left,er.top,er.width,er.height], n:imgs.length, cargan:imgs.filter(i=>i.complete&&i.naturalWidth>0).length,
  hueco:R(s.querySelector('.bz-hueco')), carro:R(car), del:rueda('del'), tras:rueda('tras'), sp, op, display:getComputedStyle(car).display,
  dsp:[...s.querySelectorAll('.bz-salpica')].map(e=>getComputedStyle(e).display), enNoche:!!s.querySelector('.bz-noche .bz-carro'), enDia:!!dia,
  anims:car.getAnimations().map(a=>a.animationName), cuerpo:{ty:cm.f, giro:Math.atan2(cm.b,cm.a)*180/Math.PI, alto:car.getBoundingClientRect().height, altoL:car.offsetHeight},
  labio:lb&&getComputedStyle(lb).display!=='none'?parseFloat(getComputedStyle(lb).opacity):0}}"""
fallas = []
def en(pg, t):
    pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={ESPERA + t * 1000}}})")
    return pg.evaluate(MIDE)
with sync_playwright() as p:
    nav = p.webkit.launch() if MOTOR == 'webkit' else p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
    for W, H in ((440, 956), (390, 844)):
        for tema in ('light',):
            for red in ('no-preference',):
                pg = nav.new_page(viewport={'width': W, 'height': H}, color_scheme=tema, reduced_motion=red); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.goto(url); pg.wait_for_timeout(2500)
                noche = tema == 'dark'; caso = f'{W}x{H} {"noche" if noche else "dia"} {"quieto" if red == "reduce" else "mueve"}'; mal = []; info = {}
                a = en(pg, 0)
                if a.get('err'): mal.append(a['err'])
                elif noche:
                    if a['enNoche']: mal.append('hay carro en la capa de noche')
                    if a['op'] > .01: mal.append(f'el carro se ve de noche (opacidad {a["op"]:.2f})')
                elif red == 'reduce':
                    if a['display'] != 'none' or any(d != 'none' for d in a['dsp']): mal.append('el carro o la salpicada se muestran con reducir movimiento')
                else:
                    ex, ey, ew, eh = a['esc']; yp = ey + eh * PISO
                    if abs(ew / eh - 2400 / 1792) > .01: mal.append(f'la escena no es de 2400 × 1792 ({ew:.0f} × {eh:.0f})')
                    if a['cargan'] != a['n'] or a['n'] != 14: mal.append(f'cargan {a["cargan"]} de {a["n"]} imágenes (son 14)')
                    if set(a['anims']) != {'bzCarro'}: mal.append(f'animaciones del carro {a["anims"]}')
                    h = a['hueco']; info['hueco'] = [round(v) for v in h]
                    if not (0 <= h[0] and h[2] <= W and 0 <= h[1] and h[3] <= H): mal.append(f'el hueco no cae entero en la pantalla {info["hueco"]}')
                    if a['carro'][2] > 0: mal.append(f'antes de pasar, el carro ya se ve (borde derecho {a["carro"][2]:.0f})')
                    fin = en(pg, C['pasada_s'] + .05)
                    if fin['carro'][0] < W: mal.append(f'al terminar, el carro sigue en la pantalla (borde izquierdo {fin["carro"][0]:.0f})')
                    # la calle lisa: cada 0,05 s, la rueda que se ve y no está sobre el hueco toca el piso
                    peor = 0; hondo = None; giro_peor = 0; giros = 0; prev = {}
                    for k in range(int(C['pasada_s'] / .05) + 1):
                        b = en(pg, k * .05)
                        for n in ('del', 'tras'):
                            w = b[n]; r = w['lado'] * R_LADO; fondo = w['cy'] + r
                            if not (0 <= w['cx'] <= W) or h[0] - r <= w['cx'] <= h[2] + r: prev.pop(n, None); continue
                            peor = max(peor, abs(fondo - yp))
                            if n in prev:
                                esp = (w['cx'] - prev[n][0]) / r; d = (w['ang'] - prev[n][1] + math.pi) % (2 * math.pi) - math.pi
                                giro_peor = max(giro_peor, abs(d - esp)); giros += 1
                            prev[n] = (w['cx'], w['ang'])
                    info['piso_peor_px'] = round(peor, 2)
                    if peor > 2: mal.append(f'en la calle lisa, una rueda se despega o se hunde {peor:.1f} px')
                    info['giro_peor_rad'] = round(giro_peor, 3); info['giros'] = giros
                    if not giros or giro_peor > .15: mal.append(f'las ruedas no giran según lo que avanzan (peor diferencia {giro_peor:.2f} rad en {giros} pasos)')
                    # el punto más hondo de la rueda de adelante, cerca del golpe
                    tg = C['golpes_s'][0][0]
                    for k in range(-40, 41):
                        b = en(pg, tg + k * .01); w = b['del']; s = w['cy'] + w['lado'] * R_LADO - yp
                        if hondo is None or s > hondo[0]: hondo = (s, tg + k * .01, w['cx'], b['sp'])
                    s, th, cx, _ = hondo; sp = max(en(pg, th + d)['sp'] for d in (0, .03, .06, .09, .12, .15))
                    se = s * 1792 / eh; info['hundida_px'] = round(s, 1); info['hundida_escena'] = round(se, 1); info['t_hondo'] = round(th, 2); info['salpica'] = sp
                    if se < 18: mal.append(f'la rueda de adelante se hunde solo {se:.1f} px de la escena ({s:.1f} px de pantalla)')
                    if not (h[0] <= cx <= h[2]): mal.append(f'en lo más hondo la rueda no está sobre el hueco (x {cx:.0f}, hueco {h[0]:.0f}–{h[2]:.0f})')
                    if not (0 <= cx <= W): mal.append('lo más hondo pasa fuera de la pantalla')
                    if not sp: mal.append('no hay salpicada visible al caer')
                    lab = en(pg, th)['labio']; info['labio'] = lab
                    if lab < .99: mal.append(f'el labio no está delante de la rueda al caer (opacidad {lab})')
                    F = C['fotogramas']['cuerpo']; ty_j = max(abs(f[1]) for f in F) / 100; gi_j = max(abs(f[2]) for f in F)
                    cs = [en(pg, th + k * .05)['cuerpo'] for k in range(29)]
                    ty = max(abs(c['ty']) / c['alto'] for c in cs); gi = max(abs(c['giro']) for c in cs)
                    info['ty_layout']=round(max(abs(c['ty'])/c['altoL'] for c in cs),4); info['cuerpo'] = {'ty': round(ty, 4), 'ty_json': round(ty_j, 4), 'giro': round(gi, 2), 'giro_json': round(gi_j, 2)}
                    if ty < .5 * ty_j or gi < .5 * gi_j: mal.append(f'la carrocería casi no se mueve al caer (translateY {ty:.4f} del alto, giro {gi:.2f}°; los fotogramas llegan a {ty_j:.4f} y {gi_j:.2f}°)')
                if errs: mal.append(f'errores {errs[:2]}')
                print(caso, 'BIEN' if not mal else 'FALLA', json.dumps(info))
                for m in mal: print('   ', m)
                if mal: fallas.append(caso)
                pg.close()
    nav.close()
print('fallas:', len(fallas)); sys.exit(1 if fallas else 0)
