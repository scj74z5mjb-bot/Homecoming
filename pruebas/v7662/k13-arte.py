"""k13-arte · spec 6r.7, 6r.9 y 6r.10: el arte de las tarjetas grandes (Wilmer, 26 oct: TUPLATA-REPISA, VENTANA-NOCHE-A; 27 oct, 6r.9: la carreta
NO está aprobada, «Debés en total» vuelve al reloj de arena de la v7.66.1; 6r.10: en «Debés en total» van las matas, clave nueva deudas,
Wilmer, tarjeta de Diseño 27 oct 01:15:21Z «3 Matas»; hourglass sigue siendo el reloj de arena, para la bienvenida).

Qué mide.
Sin pantalla (el mapa WEBP de index.html contra los PNG aprobados de arte/aprobadas/tarjetas-v7662/):
  - los PNG del repo son los aprobados (md5 anotado aquí, el de /mnt/project-files/diseno/franjas-26oct/final/; la prueba no lee esa carpeta);
  - (6r.9) hourglass (día y noche) es, texto por texto, el reloj de arena de la v7.66.1 (6156226): md5 del data:… escrito aquí, sacado con
    `git show 6156226:app/index.html` (la prueba no lee git); la carreta (md5 de hourglass en 298cb8a) no está en ninguna clave del mapa;
    el CSS de .fr-reloj en index.html es, línea por línea, el escrito aquí (hasta la v7.66.4, el de 6156226; desde la v7.66.5, el de 6r.11);
  - wallet (día y noche) es la repisa y sunrise de noche es la ventana A: cada imagen del mapa es WEBP,
    mide 1200 × 896 y se parece píxel a píxel al PNG llevado a ese tamaño (diferencia media de 3 o menos, de 255, en RGBA premultiplicado);
  - sunrise de día no cambia: el dato es el mismo de la v7.66.1 (md5 del texto data:…);
  - control: contra el PNG de la otra hora (día contra noche) la diferencia es mayor que 6, así que la medida separa.
En pantalla (datos de ejemplo «base», 320×568, 360×640, 390×844 y 440×956, de día y de noche):
  - (6r.10) deudas (día y noche) son las matas: WEBP de 1200 × 896 que se parece píxel a píxel al PNG aprobado de arte/aprobadas/tarjetas-v7664/;
  - (6r.10) Deudas › «Debés en total» (#totalCard): la imagen son las matas del tema (md5 del data:… escrito aquí); y, como en Tu plata, el dibujo
    va de borde a borde, sin tiras, con el velo lleno donde empieza el texto y cada texto a 4,5:1 o más;
  - Tu plata › «Lo que te queda» (#moneyCard): el dibujo va de borde a borde de la tarjeta (su caja
    cubre la tarjeta por dentro del borde de 1 px, a los lados y arriba, ±0,5 px) y, en la captura, las 3 columnas de cada borde (en la franja de arriba, debajo de la
    esquina redonda y hasta la mitad del velo, donde todavía se ve el dibujo) cambian al esconder el dibujo: sin tiras del color de la tarjeta. Con la v7.66.1 la
    billetera deja tiras (2 % a cada lado, 10 % debajo de 360 px);
  - el velo está lleno donde empieza el texto (6m.4 b): en los 3 px de arriba del rótulo, a todo el ancho, esconder el dibujo no cambia nada
    (1 % de los píxeles o menos);
  - en Tu plata, cada texto de la tarjeta se lee sobre lo que tiene detrás: 4,5:1 o más en el peor píxel (la medida de v764/q12);
  - control: el centro de la franja sí cambia al esconder el dibujo (la captura ve el dibujo).
Con la v7.66.3 de 6r.8 (b6c6342) falla: hourglass es la carreta (en el mapa y en Deudas). Con la v7.66.1 (9f98a74) falla: el mapa trae el reloj, la billetera y la ventana de noche de antes; Tu plata deja tiras (y el reloj, que es un
dibujo con fondo transparente, deja ver la tarjeta en los bordes). Con el arte nuevo y el CSS de antes falla Tu plata: tiras de 2 % y de 10 %;
con el velo de antes (lleno al 57 %) falla «velo lleno».

v7.114 · spec 6bq.5b 5 y 6 (M5-2 y M5-1, Wilmer 11 nov): «Lo que te queda» (#moneyCard) y «Debés en total» (#totalCard) ya no llevan dibujo. En pantalla
se pide ahora, en los mismos 4 tamaños y 2 temas: el dibujo no ocupa lugar (caja de 0 px), esconder .fr-art no cambia ni un píxel de la tarjeta (ni dibujo
ni velo), y cada texto sigue a 4,5:1 o más. De borde a borde, sin tiras y el velo lleno ya no se miden ahí: no hay dibujo que medir. Lo de sin pantalla
(el mapa y los PNG aprobados) no cambia: la repisa y las matas siguen en el mapa. El src de #totalCard se sigue leyendo (la imagen está en la página, escondida).
"""
import base64, hashlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v764'))
from _v7662 import RAIZ, carpeta_app, esperar, mapa_webp, solo_este, EST  # noqa: E402
from q12 import peor_contraste  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageChops, ImageStat  # noqa: E402

CARPETA = os.path.join(RAIZ, 'arte', 'aprobadas', 'tarjetas-v7662')
CARPETA_V7664 = os.path.join(RAIZ, 'arte', 'aprobadas', 'tarjetas-v7664')   # 6r.10 · las matas
# 6r.10 · md5 de los PNG de /mnt/project-files/diseno/franjas-26oct/final/ y del texto data:… de deudas que da herramientas/tarjetas_v7664.py
MATAS_PNG = {'deudas-matas-dia.png': '3ab9aced876bf7013cc1ccb040541510', 'deudas-matas-noche.png': 'bfcd0ddc763c03f837775d9805dbf5e9'}
MATAS_MD5 = {'day': '51da748a1d8e9e9864842cc7bfcc3b5d', 'night': '07cb2b0897edde90fa844f4673d16a99'}
APROBADOS = {'tuplata-repisa-dia.png': '17d89c69b6d3aacc0c730d82e41140df', 'tuplata-repisa-noche.png': 'f1bd948504d35bad8fb53b4470df687f',
             'hoy-ventana-noche.png': 'e625ef8466d8776c5c07a14df0f49af7', **MATAS_PNG}
# (clave, hora) ← (PNG, PNG de control)
PIEZAS = {('wallet', 'day'): ('tuplata-repisa-dia.png', 'tuplata-repisa-noche.png'),
          ('wallet', 'night'): ('tuplata-repisa-noche.png', 'tuplata-repisa-dia.png'),
          ('sunrise', 'night'): ('hoy-ventana-noche.png', 'tuplata-repisa-noche.png'),
          ('deudas', 'day'): ('deudas-matas-dia.png', 'deudas-matas-noche.png'),
          ('deudas', 'night'): ('deudas-matas-noche.png', 'deudas-matas-dia.png')}
TAM = (1200, 896)
SUNRISE_DIA_MD5 = 'a5ecbb8a53d8be410b37f3e3f077afbb'   # md5 del data:… de sunrise.day en la v7.66.1 (9f98a74)
# 6r.9 · el reloj de arena de la v7.66.1 (6156226) y la carreta (298cb8a, 6r.7, no aprobada): md5 del texto data:… entero
RELOJ_MD5 = {'day': 'daaaa8166f026a0e205c73c21c053c0e', 'night': '3cf5a8b9cb556a733cc7435f13990bf0'}
CARRETA_MD5 = {'day': '48c376aa96c0cfdd9b41ddcd28339b4e', 'night': 'fac779d55ef2f224561e92121b4455f5'}
# 6r.9 · el CSS de .fr-reloj era el de la v7.66.1 (6156226). 6r.11 (v7.66.5, la franja igual a la de Hoy) cambia margin-top y padding-top; el velo sigue igual.
# Es un pin contra cambios sin querer, copiado del código (el spec 6r.11 da los porcentajes, no las líneas).
RELOJ_CSS = ['.franja.fr-reloj>.fr-art{left:0;width:100%;margin-top:-15%} /* v7.66.5 · spec 6r.11 · la franja igual a la de Hoy */',
             '.franja.fr-reloj>.fr-art:after{background:linear-gradient(to bottom,transparent 42%,var(--fr-bg) 52%)}',
             '.franja.fr-reloj>.fr-body{padding-top:26%}body.compacta #view .franja.fr-reloj>.fr-art{margin-top:-25%}body.compacta #view .franja.fr-reloj>.fr-body{padding-top:16%}']
TOPE, CONTROL = 3.0, 6.0


def dif(a, b):
    return round(sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 4, 2)


def sin_pantalla(R):
    mapa = mapa_webp(os.path.join(carpeta_app(), 'index.html')) or {}
    png = {}
    for nombre, md5 in APROBADOS.items():
        ruta = os.path.join(CARPETA_V7664 if nombre in MATAS_PNG else CARPETA, nombre)
        datos = open(ruta, 'rb').read() if os.path.exists(ruta) else b''
        R[f'ok_png_{nombre[:-4]}_es_el_aprobado'] = hashlib.md5(datos).hexdigest() == md5
        if datos:
            png[nombre] = Image.open(io.BytesIO(datos)).convert('RGBA')
    for (clave, hora), (nombre, otro) in PIEZAS.items():
        k = f'{clave}_{hora}'
        uri = (mapa.get(clave) or {}).get(hora, '')
        es_webp = uri.startswith('data:image/webp;base64,')
        R[f'ok_{k}_es_webp'] = es_webp
        if not es_webp or nombre not in png:
            R[f'ok_{k}_es_el_arte_nuevo'] = False
            continue
        crudo = base64.b64decode(uri.split(',', 1)[1])
        im = Image.open(io.BytesIO(crudo)).convert('RGBA')
        R[f'info_{k}'] = {'tamano': im.size, 'kb': round(len(crudo) / 1024, 1)}
        R[f'ok_{k}_mide_1200x896'] = im.size == TAM
        a = im.convert('RGBa')
        ref = png[nombre].convert('RGBa').resize(im.size, Image.LANCZOS)
        ctl = png[otro].convert('RGBa').resize(im.size, Image.LANCZOS)
        R[f'info_{k}']['dif'] = dif(a, ref)
        R[f'info_{k}']['dif_control'] = dif(a, ctl)
        R[f'ok_{k}_es_el_arte_nuevo'] = R[f'info_{k}']['dif'] <= TOPE
        R[f'ok_control_{k}_la_otra_se_nota'] = R[f'info_{k}']['dif_control'] > CONTROL
    for hora in ('day', 'night'):
        h = hashlib.md5((mapa.get('hourglass') or {}).get(hora, '').encode()).hexdigest()
        R[f'info_hourglass_{hora}_md5'] = h
        R[f'ok_hourglass_{hora}_es_el_reloj_de_la_v7661'] = h == RELOJ_MD5[hora]
    todos = {hashlib.md5(d.encode()).hexdigest(): f'{k}.{h}' for k, v in mapa.items() if isinstance(v, dict) for h, d in v.items() if isinstance(d, str)}
    R['info_imagenes_del_mapa'] = len(todos)
    R['ok_control_el_mapa_tiene_imagenes'] = len(todos) > 20
    R['ok_la_carreta_no_esta_en_el_mapa'] = not [todos[m] for m in CARRETA_MD5.values() if m in todos]
    if not R['ok_la_carreta_no_esta_en_el_mapa']:
        R['info_carreta_en'] = [todos[m] for m in CARRETA_MD5.values() if m in todos]
    R['ok_control_reloj_y_carreta_distintos'] = not set(RELOJ_MD5.values()) & set(CARRETA_MD5.values())
    css = [l.strip() for l in open(os.path.join(carpeta_app(), 'index.html'), encoding='utf-8') if not l.startswith('const WEBP=') and 'fr-reloj' in l and '<section' not in l]
    R['info_css_fr_reloj'] = css
    R['ok_css_fr_reloj_es_el_de_6r11'] = css == RELOJ_CSS
    sd = (mapa.get('sunrise') or {}).get('day', '')
    R['info_sunrise_day_md5'] = hashlib.md5(sd.encode()).hexdigest()
    R['ok_sunrise_day_no_cambia'] = R['info_sunrise_day_md5'] == SUNRISE_DIA_MD5


# La tarjeta, su dibujo, la franja donde se miran los bordes (debajo de la esquina redonda y antes del velo) y los textos.
MIDE_JS = r"""(sel)=>{const c=document.querySelector(sel);if(!c)return null;c.scrollIntoView({block:'start'});window.scrollBy(0,-70);
 const img=c.querySelector('.fr-art img,.fr-art svg');if(!img)return {tarjeta:true};const cr=c.getBoundingClientRect(),ar=img.getBoundingClientRect(),q=getComputedStyle(c);
 const rad=parseFloat(q.borderTopLeftRadius)||0,body=c.querySelector('.fr-body .eyebrow'),br=body?body.getBoundingClientRect():null;
 const g=getComputedStyle(c.querySelector('.fr-art'),'::after').backgroundImage,m=/(?:transparent|rgba\(0, 0, 0, 0\))\s+([\d.]+)%/.exec(g),pc=(g.match(/[\d.]+%/g)||[]).map(parseFloat),velo=m&&pc.length>=2?ar.top+ar.height*(pc[0]+pc[1])/200:(br?br.top:cr.top+40);
 const y0=cr.top+rad+2,y1=Math.min(velo,br?br.top:velo)-2;
 const bl=c.clientLeft,bt=c.clientTop,bw=c.offsetWidth-c.clientWidth-c.clientLeft;
 return {tarjeta:true,borde:[bl,bt,bw],carta:[cr.left+bl,cr.top+bt,cr.right-bw,cr.bottom].map(x=>Math.round(x*10)/10),arte:[ar.left,ar.top,ar.right,ar.bottom].map(x=>Math.round(x*10)/10),
   banda:[Math.round(y0*10)/10,Math.round(y1*10)/10],texto0:br?Math.round(br.top*10)/10:null,rad,vw:innerWidth}}"""


async def foto(pg):
    png = await pg.screenshot()
    im = Image.open(io.BytesIO(png)).convert('RGB')
    return im, im.width / (await pg.evaluate("()=>innerWidth"))


def cambia(a, b, esc, x0, x1, y0, y1):
    """Fracción de píxeles de la caja (en px CSS) que cambian más de 3 entre las dos capturas."""
    X0, X1, Y0, Y1 = int(x0 * esc), int(x1 * esc), int(y0 * esc), int(y1 * esc)
    if X1 <= X0 or Y1 <= Y0:
        return None
    pa = np.asarray(a.crop((X0, Y0, X1, Y1)), dtype=int)
    pb = np.asarray(b.crop((X0, Y0, X1, Y1)), dtype=int)
    return round(float((np.abs(pa - pb).max(axis=2) > 3).mean()), 3)


async def en_pantalla(R, nueva):
    for W, H in ((320, 568), (360, 640), (390, 844), (440, 956)):
        for tema in ('light', 'dark'):
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(theme=tema))
            await pg.evaluate("()=>{loadDemo('base');S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,progress:1};save(true);tab='savings';render()}")
            await esperar(pg, 700)
            # 6r.10 · Deudas: las matas del tema (las tiras, el velo y el contraste se miden abajo, como en Tu plata)
            await pg.evaluate("()=>{tab='debts';render();window.scrollTo(0,0)}"); await esperar(pg, 600)
            src = await pg.evaluate("()=>{const i=document.querySelector('#totalCard .fr-art img');return i?i.getAttribute('src')||'':''}")
            hora = 'night' if tema == 'dark' else 'day'
            k = f'deudas_{W}x{H}_{tema}'
            R[f'ok_control_{k}_hay_imagen'] = bool(src)
            R[f'info_{k}_md5'] = hashlib.md5(src.encode()).hexdigest()
            R[f'ok_{k}_las_matas_del_tema'] = R[f'info_{k}_md5'] == MATAS_MD5[hora]
            R[f'ok_{k}_no_es_el_reloj_ni_la_carreta'] = R[f'info_{k}_md5'] not in set(RELOJ_MD5.values()) | set(CARRETA_MD5.values())
            for tab, sel, nm in (('savings', '#moneyCard', 'tuplata'), ('debts', '#totalCard', 'deudasfr')):
                k = f'{nm}_{W}x{H}_{tema}'
                await pg.evaluate("(t)=>{tab=t;render();window.scrollTo(0,0)}", tab); await esperar(pg, 600)
                m = await pg.evaluate(MIDE_JS, sel); await esperar(pg, 200)
                R[f'ok_control_{k}_hay_tarjeta_y_dibujo'] = bool(m and m.get('arte'))
                if not (m and m.get('arte')):
                    continue
                c, a = m['carta'], m['arte']
                if True:   # v7.114 · spec 6bq.5b 5 (Tu plata) y 6 (Deudas): la tarjeta va sin dibujo
                    R[f'info_{k}'] = {'tarjeta_por_dentro': c, 'dibujo': a}
                    R[f'ok_control_{k}_la_tarjeta_se_ve'] = c[2] - c[0] > 100 and c[3] - c[1] > 40 and c[1] < H
                    R[f'ok_{k}_sin_dibujo_6bq5b'] = not (a[2] - a[0] > 0 and a[3] - a[1] > 0)
                    con, esc = await foto(pg)
                    await pg.evaluate("(s)=>{document.querySelector(s+' .fr-art').style.visibility='hidden'}", sel); await esperar(pg, 150)
                    sin, _ = await foto(pg)
                    await pg.evaluate("(s)=>{document.querySelector(s+' .fr-art').style.visibility=''}", sel); await esperar(pg, 150)
                    todo = cambia(con, sin, esc, c[0], c[2], max(c[1], 0), min(c[3], H))
                    R[f'info_{k}']['cambia_al_esconder_el_dibujo'] = todo
                    R[f'ok_{k}_esconder_el_dibujo_no_cambia_nada_6bq5b'] = todo == 0
                if R[f'ok_{k}_sin_dibujo_6bq5b']:
                    pass   # sin dibujo no hay bordes, tiras ni velo que medir; el contraste (abajo) se mide igual
                else:
                  R[f'info_{k}'].update({'borde': m['borde'], 'banda': m['banda'], 'tira_izq': round(a[0] - c[0], 1), 'tira_der': round(c[2] - a[2], 1)})
                  R[f'ok_{k}_dibujo_de_borde_a_borde'] = a[0] <= c[0] + .5 and a[2] >= c[2] - .5 and a[1] <= c[1] + .5
                  con, esc = await foto(pg)
                  await pg.evaluate("(s)=>{document.querySelector(s+' .fr-art').style.visibility='hidden'}", sel); await esperar(pg, 150)
                  sin, _ = await foto(pg)
                  await pg.evaluate("(s)=>{document.querySelector(s+' .fr-art').style.visibility=''}", sel); await esperar(pg, 150)
                  y0, y1 = m['banda']
                  izq = cambia(con, sin, esc, c[0], c[0] + 3, y0, y1)
                  der = cambia(con, sin, esc, c[2] - 3, c[2], y0, y1)
                  mid = cambia(con, sin, esc, (c[0] + c[2]) / 2 - 20, (c[0] + c[2]) / 2 + 20, y0, y1)
                  R[f'info_{k}'].update({'cambia_izq': izq, 'cambia_der': der, 'cambia_centro': mid})
                  R[f'ok_control_{k}_banda_con_alto'] = y1 - y0 >= 4
                  R[f'ok_control_{k}_el_centro_ve_el_dibujo'] = mid is not None and mid >= .5
                  R[f'ok_{k}_sin_tiras_a_los_lados'] = izq is not None and der is not None and izq >= .9 and der >= .9
                  t0 = m.get('texto0')
                  lleno = cambia(con, sin, esc, c[0], c[2], t0 - 3, t0) if t0 else None
                  R[f'info_{k}']['cambia_donde_empieza_el_texto'] = lleno
                  R[f'ok_{k}_velo_lleno_donde_empieza_el_texto'] = lleno is not None and lleno <= .01
                if True:   # 6r.10: también Deudas
                    d = await pg.evaluate("""(s)=>{const c=document.querySelector(s);const n=x=>String(x||'').replace(/\\s+/g,' ').trim();
                      const vis=x=>{const r=x.getBoundingClientRect(),q=getComputedStyle(x);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
                      const cr=c.getBoundingClientRect();return {rect:[cr.left,cr.top,cr.right,cr.bottom],textos:[...c.querySelectorAll('*')].filter(x=>vis(x)&&[...x.childNodes].some(k=>k.nodeType===3&&n(k.textContent))).map(x=>{const rg=document.createRange();rg.selectNodeContents(x);const r=rg.getBoundingClientRect();return {t:n(x.textContent).slice(0,40),r:[r.left,r.top,r.right,r.bottom],color:getComputedStyle(x).color}})}}""", sel)
                    cc = await peor_contraste(pg, d)
                    R[f'info_{k}_contraste'] = cc
                    R[f'ok_control_{k}_dos_textos_medidos'] = len([x for x in cc if x[1] is not None]) >= 2
                    R[f'ok_{k}_contraste_4_5'] = bool(cc) and all(x[1] is not None and x[1] >= 4.5 for x in cc)
            R[f'errores_{W}x{H}_{tema}'] = errs
            await ctx.close()


async def caso(nueva):
    R = {}
    sin_pantalla(R)
    await en_pantalla(R, nueva)
    return R


if __name__ == '__main__':
    solo_este('k13-arte', caso)
