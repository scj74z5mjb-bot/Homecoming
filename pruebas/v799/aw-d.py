"""v799/aw-d.py · spec 6aw.2 d y 6aw.5 d: en «Cuánto va a cada grupo» el nombre del grupo se ve como texto, no como una segunda caja.

Desde el texto de 6aw (sin leer el código nuevo). Los campos del nombre son #bgN_<grupo> (los nombra la v7.80). Para cada uno de los 5 grupos,
sin foco:
  · ok_*_sin_borde              ningún borde visible arriba, a la izquierda ni a la derecha (ancho 0, estilo none/hidden o color transparente);
                                abajo se acepta solo un borde de puntos (dotted), que sería la raya
  · ok_*_fondo_transparente     background-color con alfa 0 (una imagen de fondo se permite: puede ser la raya)
  · ok_*_raya_de_puntos         en la foto (device_scale_factor 2) hay, debajo del texto, un renglón con 4 o más puntos separados (cada uno de
                                6 px de foto o menos); es la raya, se mide así para no suponer cómo está hecha
  · ok_*_ancho                  el ancho del campo no pasa del ancho del texto que se ve (el nombre, o el de siempre si está vacío) + 16 px,
                                y la raya tampoco
  · ok_*_gris                   el texto escrito tiene el color de --muted (el del token, leído con un elemento de prueba)
En Casa, además:
  · ok_*_toque_44               un clic 21 px arriba y otro 21 px abajo del centro del nombre le dan el foco (se puede tocar en 44 px de alto;
                                con el ratón, porque el toque de Chromium corrige el punto hacia el blanco más cercano)
  · ok_*_con_foco_se_ve_el_borde   con el foco, en la foto se ve una orilla en los 4 lados (borde o anillo: no se supone cómo está hecho)
  · ok_control_*_guardar        escribir «Alquiler» y «Guardar» lo guarda en S.pro.grp (como hoy); 35 letras quedan en 30 (como hoy)
  · ok_*_nombre_escrito_*       con «Alquiler» guardado, al volver a abrir: sin caja, gris (--muted) y del ancho del nombre
A 320, 390 y 440, de día y de noche, ES y EN. Uso: python v799/aw-d.py ../app
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (nueva, leer, abrir_hoja, esperar, ok, combos, correr_uno)  # noqa: E402
from PIL import Image  # noqa: E402

IDS = ['casa', 'comida', 'pasajes', 'familia', 'gustos']
ABRIR = "()=>{tab='savings';render(true);shBgSplit()}"

ESTILO = """(id)=>{const e=document.getElementById(id);if(!e)return null;e.scrollIntoView({block:'center'});const q=getComputedStyle(e),r=e.getBoundingClientRect();
  const alfa=c=>{const m=String(c).match(/rgba?\\(([^)]+)\\)/);if(!m)return c==='transparent'?0:1;const p=m[1].split(/[ ,\\/]+/).filter(Boolean);return p.length>3?+p[3]:1};
  const lado=s=>({w:parseFloat(q['border'+s+'Width'])||0,st:q['border'+s+'Style'],a:alfa(q['border'+s+'Color'])});
  const vis=l=>l.w>0&&l.st!=='none'&&l.st!=='hidden'&&l.a>0;
  const txt=e.value||e.placeholder||'';const cv=document.createElement('canvas').getContext('2d');cv.font=q.font||(q.fontWeight+' '+q.fontSize+' '+q.fontFamily);
  const tw=cv.measureText(txt).width;
  const p=document.createElement('span');p.style.color='var(--muted)';e.parentElement.appendChild(p);const muted=getComputedStyle(p).color;p.remove();
  const f=document.createElement('span');f.style.color='var(--faint)';e.parentElement.appendChild(f);const faint=getComputedStyle(f).color;f.remove();
  return {id,valor:e.value,placeholder:e.placeholder,texto:txt,ancho_texto:Math.round(tw*10)/10,left:r.left,top:r.top,width:Math.round(r.width*10)/10,height:Math.round(r.height*10)/10,
    arriba:vis(lado('Top')),izq:vis(lado('Left')),der:vis(lado('Right')),abajo:vis(lado('Bottom')),abajo_estilo:q.borderBottomStyle,
    fondo:q.backgroundColor,fondo_alfa:alfa(q.backgroundColor),sombra:q.boxShadow,outline:q.outlineStyle!=='none'&&(parseFloat(q.outlineWidth)||0)>0,
    color:q.color,color_ph:getComputedStyle(e,'::placeholder').color,muted,faint,foco:document.activeElement===e,font:q.fontSize,padL:q.paddingLeft,ind:q.textIndent}}"""


def puntos(png, ancho_css, escala=2):
    """Busca la raya: renglones de la foto (tomada con el texto escondido) con 4 o más puntos (corridas de 1 a 6 px de color distinto del fondo,
    separadas por fondo). Devuelve (hay, desde, hasta) en px de CSS medidos desde la orilla izquierda de la foto."""
    im = Image.open(io.BytesIO(png)).convert('RGB'); W, H = im.size
    px = im.load()
    from collections import Counter
    fondo = Counter(px[x, y] for x in range(W) for y in range(H)).most_common(1)[0][0]
    dif = lambda c: max(abs(a - b) for a, b in zip(c, fondo))
    mejor = None
    for y in range(H):
        corr, x = [], 0
        while x < W:
            if dif(px[x, y]) > 40:
                x0 = x
                while x < W and dif(px[x, y]) > 40:
                    x += 1
                corr.append((x0, x))
            else:
                x += 1
        if len(corr) >= 4 and all(b - a <= 6 for a, b in corr):
            if not mejor or len(corr) > len(mejor[0]):
                mejor = (corr, y)
    if not mejor:
        return False, None, None
    c = mejor[0]
    return True, round(c[0][0] / escala, 1), round(c[-1][1] / escala, 1)


SIN_TEXTO = """(id)=>{let s=document.getElementById('__v799sintexto');if(!id){if(s)s.remove();return}
  if(!s){s=document.createElement('style');s.id='__v799sintexto';document.head.appendChild(s)}
  s.textContent='#'+id+',#'+id+'::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;caret-color:transparent!important;text-shadow:none!important}'}"""


async def raya(pg, e):
    """Foto del campo con 4 px de margen a los lados y 3 abajo, con su texto escondido (solo para la foto): lo que queda de puntos es la raya."""
    clip = {'x': max(0, e['left'] - 4), 'y': e['top'], 'width': e['width'] + 8, 'height': e['height'] + 3}
    await pg.evaluate(SIN_TEXTO, e['id']); await esperar(pg, 80)
    png = await pg.screenshot(clip=clip)
    await pg.evaluate(SIN_TEXTO, None)
    hay, x0, x1 = puntos(png, clip['width'])
    return hay, (None if x0 is None else round(x1 - x0, 1))


async def borde_en_la_foto(pg, e, m=8, escala=2):
    """Foto del campo con m px de margen. En el medio de cada orilla (±2 px de la orilla del campo) tiene que haber un píxel que se distinga
    (más de 40 en algún canal) del de afuera (a m px) y del de adentro (a 4 px de la orilla, antes del texto)."""
    clip = {'x': max(0, e['left'] - m), 'y': max(0, e['top'] - m), 'width': e['width'] + 2 * m, 'height': e['height'] + 2 * m}
    im = Image.open(io.BytesIO(await pg.screenshot(clip=clip))).convert('RGB'); px = im.load(); W, H = im.size
    dif = lambda a, b: max(abs(x - y) for x, y in zip(a, b))
    L, T = (e['left'] - clip['x']) * escala, (e['top'] - clip['y']) * escala
    R_, B = L + e['width'] * escala, T + e['height'] * escala
    cy, cx = int((T + B) / 2), int(L + min(e['width'], 30) * escala / 2)
    def orilla(puntos, afuera, adentro):
        return any(dif(px[x, y], px[afuera[0], afuera[1]]) > 40 and dif(px[x, y], px[adentro[0], adentro[1]]) > 40 for x, y in puntos if 0 <= x < W and 0 <= y < H)
    r = 2 * escala
    return {'izq': orilla([(int(L) + d, cy) for d in range(-r, r + 1)], (1, cy), (int(L + 4 * escala), cy)),
            'der': orilla([(int(R_) + d, cy) for d in range(-r, r + 1)], (W - 2, cy), (int(R_ - 4 * escala), cy)),
            'arriba': orilla([(cx, int(T) + d) for d in range(-r, r + 1)], (cx, 1), (cx, int(T + 4 * escala))),
            'abajo': orilla([(cx, int(B) + d) for d in range(-r, r + 1)], (cx, H - 2), (cx, int(B - 4 * escala)))}


async def sin_foco(pg, R, t, id):
    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 200)
    e = await pg.evaluate(ESTILO, 'bgN_' + id); await esperar(pg, 150)
    e = await pg.evaluate(ESTILO, 'bgN_' + id)
    if not e:
        ok(R, f'{t}_existe', False, 'no hay #bgN_' + id); return None
    ok(R, f'{t}_sin_borde', not (e['arriba'] or e['izq'] or e['der'] or (e['abajo'] and e['abajo_estilo'] != 'dotted')), e)
    ok(R, f'{t}_fondo_transparente', e['fondo_alfa'] == 0, e['fondo'])
    hay, largo = await raya(pg, e)
    ok(R, f'{t}_raya_de_puntos', hay, {'largo': largo})
    ok(R, f'{t}_ancho', e['width'] <= e['ancho_texto'] + 16.5 and (largo is None or largo <= e['ancho_texto'] + 16.5),
       {'ancho': e['width'], 'texto': e['texto'], 'ancho_texto': e['ancho_texto'], 'raya': largo})
    ok(R, f'{t}_gris', e['color'] == e['muted'], {'color': e['color'], 'muted': e['muted']})
    # vacío: se ve el de siempre «en gris» (6aw.2 d). El spec no dice si es --muted o --faint: se anota
    if not e['valor']:
        R[f'info_{t}_color_del_nombre_de_siempre'] = {'placeholder': e['color_ph'], 'muted': e['muted'], 'faint': e['faint']}
    return e


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos():
        k = f'{W}_{tema}_{lang}'
        ctx, pg, errs = await nueva(b, W, H, tema, lang)
        try:
            h = await abrir_hoja(pg, ABRIR)
            ok(R, f'control_{k}_pantalla', h['abierta'] and h['full'], h)
            for id in IDS:
                await sin_foco(pg, R, f'{k}_{id}', id)
            # tocar en 44 px de alto: 21 px arriba y abajo del centro del nombre caen en el campo (o en algo que le da el foco)
            tocados = []
            for dy in (-21, 21):
                await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 200)
                e = await pg.evaluate(ESTILO, 'bgN_casa'); await esperar(pg, 100)
                e = await pg.evaluate(ESTILO, 'bgN_casa')
                cx = e['left'] + min(12, e['width'] / 2); cy = e['top'] + e['height'] / 2
                await pg.mouse.click(cx, cy + dy); await esperar(pg, 250)
                tocados.append(await pg.evaluate("()=>document.activeElement&&document.activeElement.id"))
            ok(R, f'{k}_casa_toque_44', tocados == ['bgN_casa', 'bgN_casa'], {'tocado': tocados, 'centro': [cx, cy], 'alto': e['height']})
            # con el foco: el borde se ve (en la foto: en las 4 orillas hay una línea distinta de lo de afuera y de lo de adentro)
            await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 150)
            await pg.focus('#bgN_casa'); await esperar(pg, 300)
            f = await pg.evaluate(ESTILO, 'bgN_casa')
            orillas = await borde_en_la_foto(pg, f)
            ok(R, f'{k}_casa_con_foco_se_ve_el_borde', f['foco'] and all(orillas.values()), {'orillas': orillas, 'sombra': f['sombra'], 'rect': [f['left'], f['top'], f['width'], f['height']]})
            # controles de la foto: la caja del monto (sin foco) tiene sus 4 orillas; el renglón «Lo básico al mes» no las tiene
            await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 200)
            mo = await pg.evaluate(ESTILO, 'bgA_casa'); await esperar(pg, 100)
            mo = await pg.evaluate(ESTILO, 'bgA_casa')
            om = await borde_en_la_foto(pg, mo)
            ok(R, f'control_{k}_foto_ve_la_caja_del_monto', all(om.values()), om)
            fila = await pg.evaluate("()=>{const s=document.getElementById('bgSum');const f=s&&(s.closest('div')||s);if(!f)return null;f.scrollIntoView({block:'center'});const r=f.getBoundingClientRect();return {left:r.left+40,top:r.top,width:Math.max(10,r.width-80),height:r.height}}")
            await esperar(pg, 150)
            fila = await pg.evaluate("()=>{const s=document.getElementById('bgSum');const f=s&&(s.closest('div')||s);if(!f)return null;const r=f.getBoundingClientRect();return {left:r.left+40,top:r.top,width:Math.max(10,r.width-80),height:r.height}}")
            of = await borde_en_la_foto(pg, fila) if fila else None
            ok(R, f'control_{k}_foto_no_ve_orillas_en_un_renglon', bool(of) and not all(of.values()), of)
            # escribir y «Guardar» (como hoy)
            await pg.evaluate("()=>document.getElementById('bgN_casa').select()")
            await pg.keyboard.type('Alquiler'); await esperar(pg, 150)
            await pg.click('#sheet [data-action=bg-save]'); await esperar(pg, 700)
            n = await pg.evaluate("()=>{const g=(S.pro.grp||[]).find(x=>x.id==='casa');return g?g.n:null}")
            guardado = await pg.evaluate("()=>{for(const k of Object.keys(localStorage)){if((localStorage.getItem(k)||'').includes('\"Alquiler\"'))return true}return false}")
            ok(R, f'control_{k}_guardar', n == 'Alquiler' and guardado, {'n': n, 'localStorage': guardado})
            await abrir_hoja(pg, ABRIR)
            e2 = await sin_foco(pg, R, f'{k}_casa_nombre_escrito', 'casa')
            ok(R, f'control_{k}_nombre_escrito_se_ve', bool(e2) and e2['valor'] == 'Alquiler', e2 and e2['valor'])
            # máximo 30 letras (como hoy)
            await pg.click('#bgN_comida'); await pg.keyboard.type('A' * 35); await esperar(pg, 150)
            v = await pg.evaluate("()=>document.getElementById('bgN_comida').value")
            await pg.click('#sheet [data-action=bg-save]'); await esperar(pg, 600)
            n2 = await pg.evaluate("()=>{const g=(S.pro.grp||[]).find(x=>x.id==='comida');return g?g.n:null}")
            ok(R, f'control_{k}_30_letras', len(v) <= 30 and n2 is not None and len(n2) <= 30, {'campo': len(v), 'guardado': n2 and len(n2)})
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('aw-d', caso)
