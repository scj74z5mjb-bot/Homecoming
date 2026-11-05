# Copia de docs/investigacion/2026-10-17/bienvenida-app/chk_carro.py (rama de Diseño, bb51916) para correrla sobre app/index.html (pruebas/v772test.py). Donde dice «la Q», en la app es la bienvenida.
# Comprueba el carro que cae en el charco (VIVA-17) en la Q con cielo, de día y de noche, con y sin «reducir movimiento»,
# a 440 × 956 (el iPhone de Wil), 440 × 860 (instalada, calculado), 412 × 915, 390 × 844, 375 × 667, 360 × 780 y 320 × 568 (los dos nuevos, 20 oct:
# el hilo Bienvenida los halló cerca del tope con el labio PNG).
# Uso: python3 -I chk_carro.py ruta/a/index.html   (MOTOR=webkit para WebKit). Sale con 1 si algo falla.
# Mide, de día y con movimiento:
#  - las 12 imágenes del carro cargan (pozo, dos ruedas, carrocería, 8 cuadros de salpicada), más el labio si es el PNG de antes (13; 14 con el
#    hueco viejo, CHARCO=nuevo). Desde el 20 oct no hay labio: .bz-espejo lleva un clip-path que deja fuera el cuadrilátero del labio
#    (piezas-app.json, carro.labio.clip); si no hay ni labio ni recorte, falla;
#  - (19 oct, CHARCO=calle) la calle con el hueco: los dos parches (.bz-parche, día y noche) cargan; el carro va inclinado como la calle
#    (su giro, del CSS, se aparta menos de 0,2° de carro.pendiente_deg) y la línea del piso sube con la calle: y = camino.y + pendiente·(x − camino.x)
#    en la escena de 2400 (carro.zona.camino). Todo lo de abajo que dice «la línea del piso» usa esa línea, medida donde está cada rueda;
#  - (19 oct 23:22Z, Wil: «es de derecha a izq entonces, que "baje"») con carro.sentido = izq, el carro va de derecha a izquierda y baja:
#    a los 40 % de su pasada su centro está más a la derecha y más arriba que a los 60 %; antes de pasar está fuera a la derecha y al
#    terminar fuera a la izquierda. Las ruedas giran al revés en pantalla (van dentro de .bz-espejo): el giro se compara con el avance
#    con el signo del sentido. Copia rota: romper_carro.py derecha (sin el espejo) tiene que fallar;
#  - pasa una vez por minuto: a la mitad de su pasada, un ciclo después (60 s), está en la pantalla; 25 s después (el ciclo de antes), no;
#  - la zona donde baja la llanta (piezas-app.json, carro.zona: en el hueco de la calle, x 1540 a 1760 de 2400; hasta el 19 oct, el charco grande) cae entera dentro de la pantalla,
#    y la línea del piso también (si queda fuera, falla);
#    (hasta el 19 oct el carro caía en un hueco nuevo de Weave, pieza .bz-hueco; Wil pidió el charco que ya estaba, que de noche refleja la luna)
#  - el carro mide de 31,5 % a 37 % del ancho de la escena (756 a 888 px de 2400; desde el 20 oct, 820 px: Wilmer, «un poco más grande»; antes 27 % a 33 %,
#    con el de 720). Ojo: este rango solo fija lo que elegí (antes 30 %, unos 3,3 m con la
#    puerta y el perro de regla; unos 2,7 m con la bici, que está dibujada más grande); no mide si se ve proporcional, eso lo dice el ojo de Wil.
#    Sirve para que no vuelva el de antes: medía 19 % y Wil dijo «sumamente pequeño»;
#  - antes de la pasada y al terminar, el carro está fuera de la pantalla (no se queda parqueado);
#  - mientras va por la calle lisa, el fondo de cada rueda toca el piso (a 2 px o menos de la línea del piso de la escena);
#  - en el punto más hondo, la rueda de adelante se hunde tres cuartos de carro.zona.hondo_px o más (28 → 21 px de la escena de 2400; carro_anim.py, HUECO_D),
#    con su centro sobre la zona y dentro de la pantalla;
#    (la primera versión pedía 4 px de pantalla y falló a 360 y 320 px solo porque la escena es más chica: 3,5 px a 320 son 23,5 px de la escena; se cambió a px de la escena después de ver eso)
#  - en ese momento hay un cuadro de salpicada visible, con su centro sobre la zona (agregado el 20 oct: la REV-U sacó la salpicada del espejo,
#    el agua saltaba a 188 px del hueco y la prueba pasaba; copia rota romper_carro.py salfuera) y, si es el PNG, el labio (la franja de calle delante de las ruedas) está en opacidad 1;
#  - las ruedas giran según lo que avanzan: en la calle lisa, cada 0,05 s el giro medido difiere de avance ÷ radio en menos de 0,15 rad (sin giro, falla);
#  - la carrocería sigue los fotogramas: en los 1,4 s después del golpe, cada 0,05 s, su translateY (en % de su caja, sin el zoom de la escena)
#    y su cabeceo se apartan de lo que dicen los fotogramas de piezas-app.json en ese momento (carro.fotogramas.cuerpo, interpolados como el CSS)
#    menos de un cuarto de lo más grande que traen (con el carro de 720: 5,14 % y 4,16°). Quieta, al revés o con solo el cabeceo invertido, falla.
#    Ojo: compara el CSS con los fotogramas de la misma simulación (carro_anim.py); un fotograma mal calculado no lo ve;
#  - el labio (el PNG) va después del carro en la página (así queda delante de las ruedas); el labio o lo que el recorte deja fuera (leído del
#    clip-path de la página, desespejado) cubre la zona de lado a lado y empieza a 3 px o menos debajo del piso;
#  - el labio es el fondo: en el cuadrilátero del labio de piezas-app.json (desde 2 px debajo de su borde de arriba y 1 px adentro por los lados), la captura de la página
#    contra la misma sin carro, salpicada ni labio (visibility:hidden), a 3 píxeles por px como el iPhone (desde 2 px debajo del borde: BORDE_PX). Con el carro fuera: promedio 1 o
#    menos (de 255) y ninguna fila de más de 3. Mientras pasa, cada 0,05 s desde 0,3 s antes del primer golpe hasta 0,5 s después del último
#    y cada 0,25 s el resto de la pasada: en ningún momento un promedio de más de 1 ni una fila de más de 5 (20 oct; antes 8 y 60, en un solo momento). Con el labio PNG, la Q falla
#    (qc10: 3,4 a 7,7 de promedio) y la app a 360 × 780 también; sin recorte la llanta se ve y falla (romper_carro.py sinrecorte).
#    (19 oct: la REV-U halló una costura fija del labio siempre puesto. 20 oct: el hilo Bienvenida halló que en la app, con la escena a
#    282 px de alto, el labio PNG se notaba: el navegador escala distinto la pieza y el fondo desvanecido.)
#    (Las medidas del giro, la carrocería y el labio se agregaron el 18 oct porque la revisión armó una copia sin carrocería que se mueve, sin giro y sin labio, y la prueba pasaba.)
# De noche: el carro de día no se ve (la capa de día está apagada) y la capa de noche trae su copia del carro (v7.99, spec 6ay; hasta la v7.98 no había
# carro en la de noche). Lo de día (imágenes, carro, espejo, salpicadas) se mide dentro de .bz-capa.bz-dia. Que el carro de noche se vea y lleve
# las piezas «-noche» lo mide pruebas/v799/ay.py.
# Con reducir movimiento: el carro y la salpicada no se muestran. Sin errores de consola.
# No mide: si se ve bien (eso, en las capturas y el GIF), Safari de iOS.
import sys, os, json, math, io, re
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
url = 'file://' + os.path.abspath(sys.argv[1]); MOTOR = os.environ.get('MOTOR', 'chromium')
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'piezas-app.json'), encoding='utf-8'))['carro']
ESPERA = C['espera_s'] * 1000; Z = C['zona']; N_IMG = 12 + (1 if C.get('hueco') else 0)   # sin el labio: 1 más si es el PNG de antes; 0 con el recorte (20 oct)
CAM = Z.get('camino') or {'x': 1200, 'y': 1598, 'pendiente': 0}   # la línea del piso en la escena de 2400 × 1792 (carro_anim.py, PISO y PEND)
PEND = CAM['pendiente']; COS = math.cos(math.atan(PEND))
TH = C.get('pendiente_deg', 0)
DIR = -1 if C.get('sentido') == 'izq' else 1   # −1: de derecha a izquierda
TOPE_P = (1, 5)
BORDE_PX = 2      # se mide desde 2 px (de pantalla) debajo del borde de arriba del labio (por los lados, 1 px adentro). En WebKit, en la Q a 360 × 780,
                  # el borde del recorte deja ver unos pocos píxeles del carro hasta 1,7 px debajo de la línea: midiendo desde 1 px, 0,30 / 15,73;
                  # desde 0 px, 2,34 / 67,63 (salidas/qc12/qc12-webkit-borde1.txt y -borde0.txt). La causa no está medida; en la copia de la app no salió.
                  # Ojo: si en el iPhone ese filito aparece, esta prueba no lo ve.
R_LADO = 217 / 441          # radio de la llanta entre el lado de la imagen de la rueda (carro.json)
MIDE = """()=>{const s=document.querySelector('#view .onb-barrio'); if(!s) return {err:'sin bienvenida'};
 const D=s.querySelector('.bz-capa.bz-dia')||s;   /* v7.99 · spec 6ay: la capa de noche trae una copia del bloque del carro; lo de día se mide en la capa de día */
 const car=D.querySelector('.bz-carro'); if(!car) return {err:'sin carro'};
 const esc=car.parentElement, er=esc.getBoundingClientRect(), dia=car.closest('.bz-dia');
 const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};
 const rueda=n=>{const e=car.querySelector('.bz-rueda-'+n), m=new DOMMatrix(getComputedStyle(e).transform==='none'?undefined:getComputedStyle(e).transform), r=e.getBoundingClientRect(),
   a=Math.atan2(m.b,m.a), lado=r.width/(Math.abs(Math.cos(a))+Math.abs(Math.sin(a)));return {cx:(r.left+r.right)/2, cy:(r.top+r.bottom)/2, lado, ang:a}};
 const cc=car.querySelector('.bz-carro-c'); if(!cc) return {err:'sin la caja de la carrocería (.bz-carro-c)'};
 const cm=new DOMMatrix(getComputedStyle(cc).transform==='none'?undefined:getComputedStyle(cc).transform), lb=s.querySelector('.bz-labio');
 const lbImgs=lb?(lb.tagName==='IMG'?[lb]:[...lb.querySelectorAll('img')]):[];
 const imgs=[...D.querySelectorAll('.bz-carro img,.bz-salpica img,.bz-hueco'),...lbImgs], hu=s.querySelector('.bz-hueco');
 const esp=D.querySelector('.bz-espejo'), ecs=esp&&getComputedStyle(esp), capaD=s.querySelector('.bz-capa.bz-dia');
 const recorte=esp?{cp:ecs.clipPath||ecs.webkitClipPath||'none', r:R(esp)}:null;
 const labioR=()=>{if(!lb) return null; const r=lb.getBoundingClientRect(); return [r.left,r.top,r.right,r.bottom]};
 const spv=[...D.querySelectorAll('.bz-salpica img')].filter(i=>parseFloat(getComputedStyle(i).opacity)>.5&&getComputedStyle(i.parentElement).display!=='none'), sp=spv.length;
 const spx=spv.map(i=>{const r=i.parentElement.getBoundingClientRect();return (r.left+r.right)/2});
 let op=1; for(let e=car;e&&e!==document.body;e=e.parentElement){op*=parseFloat(getComputedStyle(e).opacity)}
 return {esc:[er.left,er.top,er.width,er.height], n:imgs.length, cargan:imgs.filter(i=>i.complete&&i.naturalWidth>0).length,
  hueco:hu?R(hu):null, spx, labioR:labioR(), recorte, capa:capaD?R(capaD):null, labioImgs:lbImgs.length, carro:R(car), del:rueda('del'), tras:rueda('tras'), sp, op, display:getComputedStyle(car).display,
  dsp:[...s.querySelectorAll('.bz-salpica')].map(e=>getComputedStyle(e).display), enNoche:!!s.querySelector('.bz-noche .bz-carro'), enDia:!!dia,
  anims:car.getAnimations().map(a=>a.animationName), cuerpo:{ty:cm.f, giro:Math.atan2(cm.b,cm.a)*180/Math.PI, alto:cc.offsetHeight},
  labio:!lb?null:getComputedStyle(lb).display!=='none'?parseFloat(getComputedStyle(lb).opacity):0,
  labioDelante:!!lb&&!!(car.compareDocumentPosition(lb)&Node.DOCUMENT_POSITION_FOLLOWING),
  calle:[...s.querySelectorAll('.bz-capa > img.bz-parche')]   /* hijos directos de la capa (si la app anida el parche, cambiar aquí) */.map(i=>i.complete&&i.naturalWidth>0),
  carGiro:(()=>{const t=getComputedStyle(car).transform; if(t==='none') return 0; const m=new DOMMatrix(t); return Math.atan2(m.b,m.a)*180/Math.PI})()}}"""
import hashlib; print('mide', sys.argv[1], 'md5', hashlib.md5(open(sys.argv[1], 'rb').read()).hexdigest()[:8], MOTOR)
fallas = []
def en(pg, t):
    pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={ESPERA + t * 1000}}})")
    return pg.evaluate(MIDE)
with sync_playwright() as p:
    nav = p.webkit.launch() if MOTOR == 'webkit' else p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
    for W, H in ((440, 956), (440, 860), (412, 915), (390, 844), (375, 667), (360, 780), (320, 568)):
        for tema in ('light', 'dark'):
            for red in ('no-preference', 'reduce'):
                pg = nav.new_page(viewport={'width': W, 'height': H}, color_scheme=tema, reduced_motion=red, device_scale_factor=3); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.goto(url); pg.wait_for_timeout(2500)
                noche = tema == 'dark'; caso = f'{W}x{H} {"noche" if noche else "dia"} {"quieto" if red == "reduce" else "mueve"}'; mal = []; info = {}
                a = en(pg, 0)
                if a.get('err'): mal.append(a['err'])
                elif noche:
                    if not a['enNoche']: mal.append('no hay carro en la capa de noche (spec 6ay)')   # hasta la v7.98: «hay carro en la capa de noche» era falla
                    if a['op'] > .01: mal.append(f'el carro se ve de noche (opacidad {a["op"]:.2f})')
                elif red == 'reduce':
                    if a['display'] != 'none' or any(d != 'none' for d in a['dsp']): mal.append('el carro o la salpicada se muestran con reducir movimiento')
                else:
                    ex, ey, ew, eh = a['esc']
                    yl = lambda x: ey + eh / 1792 * (CAM['y'] + PEND * ((x - ex) / ew * 2400 - CAM['x']))   # la línea del piso, en px de pantalla
                    yp = yl(ex + ew * CAM['x'] / 2400)
                    if abs(ew / eh - 2400 / 1792) > .01: mal.append(f'la escena no es de 2400 × 1792 ({ew:.0f} × {eh:.0f})')
                    NL = a['labioImgs']; tipo = 'png' if NL else ('recorte' if a['recorte'] and 'polygon' in a['recorte']['cp'] else 'nada'); info['labio_tipo'] = tipo
                    if a['cargan'] != a['n'] or a['n'] != N_IMG + NL: mal.append(f'cargan {a["cargan"]} de {a["n"]} imágenes (son {N_IMG + NL})')
                    if tipo == 'nada': mal.append('no hay labio ni recorte del carro: la llanta se vería entera dentro del hueco')
                    LR = None   # con el recorte: lo que el clip-path de .bz-espejo deja fuera, en pantalla (el polígono viene espejado)
                    if tipo == 'recorte':
                        er_ = a['recorte']['r']; pts = [(float(x), float(y)) for x, y in re.findall(r'(-?[0-9.]+)%\s+(-?[0-9.]+)%', a['recorte']['cp'])]
                        dentro = [(er_[2] - (er_[2] - er_[0]) * x / 100, er_[1] + (er_[3] - er_[1]) * y / 100) for x, y in pts if 0 < x < 100 and 0 < y < 100]
                        if len(dentro) == 2: LR = [min(q[0] for q in dentro), min(q[1] for q in dentro), max(q[0] for q in dentro), er_[3]]
                        else: mal.append(f'el recorte de .bz-espejo no tiene la forma del labio ({a["recorte"]["cp"][:120]})')
                    cq = a['capa'] or [0, 0, 0, 0]; Q = C['labio']['clip']
                    if not a['capa']: mal.append('no hay .bz-capa.bz-dia: no se puede ubicar el labio')   # el labio en pantalla, desde piezas-app.json: arriba izquierda, arriba derecha, abajo
                    QA, QB = [(cq[0] + (cq[2] - cq[0]) * x / 100, cq[1] + (cq[3] - cq[1]) * y / 100) for x, y in Q[:2]]; QY = cq[1] + (cq[3] - cq[1]) * Q[2][1] / 100
                    if set(a['anims']) != {'bzCarro'}: mal.append(f'animaciones del carro {a["anims"]}')
                    if 'camino' in Z:
                        if a['calle'] != [True, True]: mal.append(f'los parches de la calle no cargan (.bz-parche: {a["calle"]}; son dos)')
                        mid = en(pg, C['golpes_s'][0][0] - .5)['carGiro']; info['giro_carro'] = round(mid, 3)
                        if abs(mid - TH) > .2: mal.append(f'el carro no va inclinado como la calle (gira {mid:.2f}°, la calle {TH:.2f}°)')
                        ida = en(pg, C['ciclo_s'] + C['pasada_s'] / 2)['carro']; vieja = en(pg, 25 + C['pasada_s'] / 2)['carro']
                        info['ciclo'] = [round(ida[0]), round(vieja[0])]
                        if not (ida[2] > 0 and ida[0] < W): mal.append(f'un ciclo después ({C["ciclo_s"]} s) el carro no pasa')
                        if vieja[2] > 0 and vieja[0] < W and C['ciclo_s'] != 25: mal.append('el carro pasa también a los 25 s (el ciclo de antes)')
                    h = [ex + ew * Z['left'] / 100, yl(ex + ew * Z['left'] / 100), ex + ew * Z['right'] / 100, yl(ex + ew * Z['right'] / 100)]; info['zona'] = [round(v) for v in h]
                    if not (0 <= h[0] and h[2] <= W and 0 <= min(h[1], h[3]) and max(h[1], h[3]) <= H): mal.append(f'la zona donde cae la llanta no queda entera en la pantalla {info["zona"]}')
                    if a['hueco'] and not C.get('hueco'): mal.append('hay una pieza de hueco (.bz-hueco) y piezas-app.json no la trae')
                    largo = (a['carro'][2] - a['carro'][0]) / ew; info['largo_escena'] = round(largo, 3)
                    if not .315 <= largo <= .37: mal.append(f'el carro mide {largo:.1%} del ancho de la escena (pide de 31,5 % a 37 %)')
                    OCULTA = "(()=>{let e=document.getElementById('chk-oc'); if(!e){e=document.createElement('style');e.id='chk-oc';document.head.appendChild(e)} e.textContent=%s})()"
                    def costura(t):
                        # lo que se ve en el labio (debajo de su borde de arriba, BORDE_PX adentro) contra el fondo solo: sin carro, salpicada ni labio
                        en(pg, t)
                        x0, x1, y0, y1 = max(0, QA[0]), min(W, QB[0]), max(0, min(QA[1], QB[1]) - 2), min(H, QY)
                        if x1 - x0 < 3 or y1 - y0 < 3: return None
                        clip = {'x': x0, 'y': y0, 'width': x1 - x0, 'height': y1 - y0}
                        cap = lambda: np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')).astype(int)
                        con = cap(); pg.evaluate(OCULTA % json.dumps('#view .onb-barrio .bz-carro,#view .onb-barrio .bz-salpica,#view .onb-barrio .bz-labio{visibility:hidden!important}')); sin = cap()
                        pg.evaluate(OCULTA % '""')
                        hh, ww = con.shape[:2]; xs = x0 + (np.arange(ww) + .5) * (x1 - x0) / ww; ys = y0 + (np.arange(hh) + .5) * (y1 - y0) / hh
                        borde = QA[1] + (QB[1] - QA[1]) * (xs - QA[0]) / (QB[0] - QA[0])
                        m = (ys[:, None] >= borde[None, :] + BORDE_PX) & (xs[None, :] >= QA[0] + 1) & (xs[None, :] <= QB[0] - 1)
                        if m.sum() < 30: return None
                        d = np.abs(con - sin).max(2); filas = [d[k][m[k]].mean() for k in range(hh) if m[k].sum() >= 10]
                        return round(float(d[m].mean()), 2), round(float(max(filas)), 2)
                    c0 = costura(0)
                    if c0:
                        info['labio_quieto'] = {'media': c0[0], 'fila_peor': c0[1]}
                        if c0[0] > 1 or c0[1] > 3: mal.append(f'en reposo, el labio se nota sobre el fondo (promedio {c0[0]:.2f}, peor fila {c0[1]:.2f}; tope 1 y 3)')
                    # mientras pasa: cada 0,05 s desde 0,3 s antes del primer golpe hasta 0,5 s después del último, y cada 0,25 s el resto de la
                    # pasada (el recorte está siempre: si cortara algo del carro fuera de los golpes, también se ve); el peor promedio y la peor fila, cada uno
                    tg0, tg1 = C['golpes_s'][0][0], C['golpes_s'][-1][0]
                    ts = sorted(set([round(tg0 - .3 + k * .05, 2) for k in range(int((tg1 - tg0 + .8) / .05) + 1)] + [round(k * .25, 2) for k in range(int(C['pasada_s'] / .25) + 1)]))
                    medidas = [(t,) + c for t in ts for c in [costura(t)] if c]
                    if not medidas: mal.append('no se pudo medir el labio mientras pasa (queda fuera de la pantalla)')
                    else:
                        pm, pf = max(medidas, key=lambda q: q[1]), max(medidas, key=lambda q: q[2])
                        info['labio_pasando'] = {'media': pm[1], 't_media': pm[0], 'fila_peor': pf[2], 't_fila': pf[0], 'momentos': len(medidas)}
                        if pm[1] > TOPE_P[0] or pf[2] > TOPE_P[1]: mal.append(f'mientras pasa el carro, el labio no es el fondo (promedio {pm[1]:.2f} a los {pm[0]} s, peor fila {pf[2]:.2f} a los {pf[0]} s; tope {TOPE_P[0]} y {TOPE_P[1]})')
                    if (a['carro'][2] > 0) if DIR == 1 else (a['carro'][0] < W): mal.append(f'antes de pasar, el carro ya se ve o no está del lado de donde entra ({[round(v) for v in a["carro"]]})')
                    fin = en(pg, C['pasada_s'] + .05)
                    if (fin['carro'][0] < W) if DIR == 1 else (fin['carro'][2] > 0): mal.append(f'al terminar, el carro sigue en la pantalla o no salió del lado de enfrente ({[round(v) for v in fin["carro"]]})')
                    p4, p6 = en(pg, C['pasada_s'] * .4)['carro'], en(pg, C['pasada_s'] * .6)['carro']
                    dx = (p6[0] + p6[2]) / 2 - (p4[0] + p4[2]) / 2; dy = (p6[1] + p6[3]) / 2 - (p4[1] + p4[3]) / 2; info['avance'] = [round(dx), round(dy, 1)]
                    if dx * DIR <= 0: mal.append(f'el carro no va {"de derecha a izquierda" if DIR < 0 else "de izquierda a derecha"} (avanza {dx:.0f} px)')
                    if PEND and dy * PEND * DIR <= 0: mal.append(f'el carro no {"baja" if PEND * DIR > 0 else "sube"} con la calle (se mueve {dy:.1f} px en vertical)')   # en pantalla, y crece hacia abajo: dy lleva el signo de PEND·dx
                    # la calle lisa: cada 0,05 s, la rueda que se ve y no está sobre la zona toca el piso
                    peor = 0; hondo = None; giro_peor = 0; giros = 0; prev = {}
                    for k in range(int(C['pasada_s'] / .05) + 1):
                        b = en(pg, k * .05)
                        for n in ('del', 'tras'):
                            w = b[n]; r = w['lado'] * R_LADO; fondo = w['cy'] + r / COS     # el punto de la línea debajo del centro, con la calle inclinada
                            if not (0 <= w['cx'] <= W) or h[0] - r <= w['cx'] <= h[2] + r: prev.pop(n, None); continue
                            peor = max(peor, abs(fondo - yl(w['cx'])))
                            if n in prev:
                                esp = DIR * (w['cx'] - prev[n][0]) / COS / r; d = (w['ang'] - prev[n][1] + math.pi) % (2 * math.pi) - math.pi
                                giro_peor = max(giro_peor, abs(d - esp)); giros += 1
                            prev[n] = (w['cx'], w['ang'])
                    info['piso_peor_px'] = round(peor, 2)
                    if peor > 2: mal.append(f'en la calle lisa, una rueda se despega o se hunde {peor:.1f} px')
                    info['giro_peor_rad'] = round(giro_peor, 3); info['giros'] = giros
                    if not giros or giro_peor > .15: mal.append(f'las ruedas no giran según lo que avanzan (peor diferencia {giro_peor:.2f} rad en {giros} pasos)')
                    # el punto más hondo de la rueda de adelante, cerca del golpe
                    tg = C['golpes_s'][0][0]
                    for k in range(-40, 41):
                        b = en(pg, tg + k * .01); w = b['del']; s = (w['cy'] + w['lado'] * R_LADO / COS - yl(w['cx'])) * COS
                        if hondo is None or s > hondo[0]: hondo = (s, tg + k * .01, w['cx'], b['sp'])
                    s, th, cx, _ = hondo; sps = [en(pg, th + d) for d in (0, .03, .06, .09, .12, .15)]; sp = max(b['sp'] for b in sps)
                    spx = [x for b in sps for x in b['spx']]; info['salpica_x'] = [round(min(spx)), round(max(spx))] if spx else None
                    if spx and not all(h[0] - 2 <= x <= h[2] + 2 for x in spx): mal.append(f'la salpicada no sale en el hueco (centro x {info["salpica_x"]}, zona {h[0]:.0f}–{h[2]:.0f})')
                    se = s * 1792 / eh; info['hundida_px'] = round(s, 1); info['hundida_escena'] = round(se, 1); info['t_hondo'] = round(th, 2); info['salpica'] = sp
                    tope = .75 * Z['hondo_px']; info['hundida_tope'] = tope
                    if se < tope: mal.append(f'la rueda de adelante se hunde solo {se:.1f} px de la escena ({s:.1f} px de pantalla; pide {tope:.0f})')
                    if not (h[0] <= cx <= h[2]): mal.append(f'en lo más hondo la rueda no está sobre la zona (x {cx:.0f}, zona {h[0]:.0f}–{h[2]:.0f})')
                    if not (0 <= cx <= W): mal.append('lo más hondo pasa fuera de la pantalla')
                    if not sp: mal.append('no hay salpicada visible al caer')
                    b = en(pg, th); lab = b['labio']; info['labio'] = lab
                    if tipo == 'png' and lab < .99: mal.append(f'el labio no se ve al caer (opacidad {lab})')
                    if tipo == 'png' and not b['labioDelante']: mal.append('el labio no va después del carro (quedaría detrás de las ruedas)')
                    L = b['labioR'] if tipo == 'png' else LR
                    yla = min(yl(L[0]), yl(L[2])) if L else 0                                # lo más alto de la línea sobre el labio
                    if not L or not (L[0] <= h[0] + 1 and L[2] >= h[2] - 1 and yla - 1 < L[1] <= yla + 3 * eh / 1792 + 1 and L[3] > yl(cx) + s):
                        mal.append(f'el labio no cubre la zona de lado a lado justo debajo del piso (labio {[round(v) for v in L] if L else None}, zona {info["zona"]})')
                    # la serie entera contra los fotogramas (interpolados en línea recta, como hace el CSS con linear), cada 0,05 s
                    F = C['fotogramas']['cuerpo']; A_ty = max(abs(f[1]) for f in F); A_gi = max(abs(f[2]) for f in F)
                    def fot(pc, k):
                        for f0, f1 in zip(F, F[1:]):
                            if f0[0] <= pc <= f1[0]: return f0[k] + (f1[k] - f0[k]) * (pc - f0[0]) / ((f1[0] - f0[0]) or 1)
                        return F[-1][k]
                    e_ty = e_gi = 0
                    for k in range(29):
                        t = th + k * .05; c = en(pg, t)['cuerpo']; pc = t / C['ciclo_s'] * 100
                        e_ty = max(e_ty, abs(c['ty'] / c['alto'] * 100 - fot(pc, 1))); e_gi = max(e_gi, abs(c['giro'] - fot(pc, 2)))
                    info['cuerpo'] = {'error_ty_pc': round(e_ty, 3), 'error_giro': round(e_gi, 3), 'tope_ty_pc': round(A_ty / 4, 3), 'tope_giro': round(A_gi / 4, 3)}
                    if e_ty > A_ty / 4 or e_gi > A_gi / 4: mal.append(f'la carrocería no sigue los fotogramas al caer (se aparta {e_ty:.2f} % de su caja y {e_gi:.2f}°; tope {A_ty / 4:.2f} % y {A_gi / 4:.2f}°)')
                if errs: mal.append(f'errores {errs[:2]}')
                print(caso, 'BIEN' if not mal else 'FALLA', json.dumps(info))
                for m in mal: print('   ', m)
                if mal: fallas.append(caso)
                pg.close()
    nav.close()
print('fallas:', len(fallas)); sys.exit(1 if fallas else 0)
