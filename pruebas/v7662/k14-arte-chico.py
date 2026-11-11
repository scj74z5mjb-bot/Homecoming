"""k14-arte-chico · spec 6r.8 (v7.66.3, pendiente del sí de Wilmer; recomendada «Volver al de antes»): el reloj de arena y la billetera de la
v7.66.1 vuelven a los lugares chicos; las tarjetas grandes siguen con el arte de 6r.7.
Corregida por 6r.9 (27 oct): la carreta no está aprobada; hourglass vuelve a ser el reloj de arena de la v7.66.1 en todos lados y la clave
hourglass_mini se quita. La bienvenida y Deudas piden hourglass = el de 6156226; wallet_mini se queda (las tres hojas) y wallet (la repisa) solo en Tu plata.

Qué mide.
Sin pantalla (el mapa WEBP de index.html):
  - wallet_mini (día y noche) es, texto por texto, el data:… de wallet de la v7.66.1 (6156226): md5 anotado aquí;
  - (6r.9) hourglass es el de la v7.66.1 (6156226), y hourglass_mini no existe en el mapa;
  - wallet sigue siendo el de la v7.66.2 (298cb8a): la repisa de 6r.7.
En pantalla (datos de ejemplo «base», 390×844, de día y de noche):
  - la bienvenida, paso 4 de 4 (.onb-hg): la imagen visible tiene el src del reloj de arena de la v7.66.1, el del tema que toca;
  - las hojas «Por día» (shPerDay) y lo básico (shEss), .card-art: el src de la billetera de la v7.66.1, del tema;
  - (v7.101, 6ba.8 7) la hoja «Qué podés mover» (shMove): el src de coins_move (las monedas que van de la pila alta a la baja), del tema, igual al PNG aprobado de arte/aprobadas/mover-v7101/ y distinto de la billetera;
  - (v7.114, spec 6bq.5b 5 y 6: M5-2 y M5-1, Wilmer 11 nov) Deudas › «Debés en total» (#totalCard) y Tu plata › «Lo que te queda» (#moneyCard) ya no
    llevan dibujo: ninguna imagen visible en la tarjeta, y la tarjeta se ve con su texto (control). Antes (6r.10 y 6r.7) se pedían ahí las matas y la
    repisa; las dos siguen en el mapa (arriba, sin pantalla) y hourglass sigue siendo el reloj (bienvenida);
  - control: los md5 de día y de noche de cada dibujo son distintos (así «el del tema» mide algo) y cada lugar tiene una imagen visible.
Los md5 son del texto data:… entero, sacados con `git show 6156226:app/index.html` y `git show 298cb8a:app/index.html` (la prueba no lee git).
Con b6c6342 (6r.8, con hourglass_mini y la carreta en Deudas) falla. Con la v7.66.2 (298cb8a) falla: los cuatro lugares chicos muestran la carreta y la repisa, y el mapa no tiene las claves _mini.
Escrita por quien construye (regla 12): lo esperado sale del spec 6r.8 (la imagen exacta de antes), no del código de la app.
"""
import base64, hashlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import carpeta_app, esperar, mapa_webp, solo_este, EST, RAIZ  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

PNG_MONEDAS = {'day': os.path.join(RAIZ, 'arte', 'aprobadas', 'mover-v7101', 'mover-monedas-day.png'), 'night': os.path.join(RAIZ, 'arte', 'aprobadas', 'mover-v7101', 'mover-monedas-night.png')}


def dif_png(uri, ruta):
    """Diferencia media por canal (color por transparencia) entre el data:… que muestra la app y el PNG aprobado (6ba.8 7), a 1200 × 900."""
    try:
        a = np.asarray(Image.open(io.BytesIO(base64.b64decode(uri.split(',', 1)[1]))).convert('RGBA'), float)
        b = np.asarray(Image.open(ruta).convert('RGBA'), float)
    except Exception:
        return 999.0
    if a.shape != b.shape:
        return 999.0
    pm = lambda x: np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)
    return float(np.abs(pm(a) - pm(b)).mean())

VIEJO = {'hourglass': {'day': 'daaaa8166f026a0e205c73c21c053c0e', 'night': '3cf5a8b9cb556a733cc7435f13990bf0'},   # v7.66.1, 6156226
         'wallet': {'day': 'c7b85fcf43b54c82f83f087385034eb5', 'night': '4d4c5d4e4a8551d488e0af8b0eb89e54'}}
NUEVO = {'hourglass': {'day': '48c376aa96c0cfdd9b41ddcd28339b4e', 'night': 'fac779d55ef2f224561e92121b4455f5'},   # v7.66.2, 298cb8a (6r.7)
         'wallet': {'day': '01d82490802126445d6416ebc772abd7', 'night': '1ffef6f6f35084c975f330f868ea3a11'}}
MONEDAS = {'coins_move': {'day': 'c49632dedd73f65f85fea70d26cfdaac', 'night': '86eb0551cc32dcef62729afce494bc9a'}}   # v7.101 · 6ba.8 7: las monedas de «Qué podés mover» (WEBP calidad 80 de arte/aprobadas/mover-v7101/); md5 del data:… entero, sacado de la v7.101
MATAS = {'deudas': {'day': '51da748a1d8e9e9864842cc7bfcc3b5d', 'night': '07cb2b0897edde90fa844f4673d16a99'}}   # 6r.10, de herramientas/tarjetas_v7664.py


def md5(s):
    return hashlib.md5((s or '').encode()).hexdigest()


def sin_pantalla(R):
    mapa = mapa_webp(os.path.join(carpeta_app(), 'index.html')) or {}
    for clave in ('hourglass', 'wallet'):
        for hora in ('day', 'night'):
            if clave == 'wallet':
                mini = (mapa.get('wallet_mini') or {}).get(hora, '')
                R[f'ok_wallet_mini_{hora}_es_el_de_la_v7661'] = md5(mini) == VIEJO['wallet'][hora]
                R[f'ok_wallet_{hora}_sigue_el_de_6r7'] = md5((mapa.get('wallet') or {}).get(hora, '')) == NUEVO['wallet'][hora]
            else:  # 6r.9
                R[f'ok_hourglass_{hora}_es_el_de_la_v7661'] = md5((mapa.get('hourglass') or {}).get(hora, '')) == VIEJO['hourglass'][hora]
            R[f'ok_control_{clave}_{hora}_viejo_y_nuevo_distintos'] = VIEJO[clave][hora] != NUEVO[clave][hora]
        R[f'ok_control_{clave}_dia_y_noche_distintos'] = VIEJO[clave]['day'] != VIEJO[clave]['night'] and NUEVO[clave]['day'] != NUEVO[clave]['night']
    for hora in ('day', 'night'):   # v7.101 · spec 6ba.8 7: «Qué podés mover» usa coins_move (las monedas), no wallet_mini; el mapa lo trae, igual al PNG aprobado
        uri = (mapa.get('coins_move') or {}).get(hora, '')
        R[f'ok_coins_move_{hora}_es_el_aprobado'] = md5(uri) == MONEDAS['coins_move'][hora] and dif_png(uri, PNG_MONEDAS[hora]) <= 1.5
        R[f'ok_control_coins_move_{hora}_no_es_la_billetera'] = md5(uri) != VIEJO['wallet'][hora]
    R['ok_hourglass_mini_no_existe'] = 'hourglass_mini' not in mapa   # 6r.9: sería la misma imagen dos veces
    R['ok_control_el_mapa_se_leyo'] = 'wallet' in mapa and 'hourglass' in mapa


# El src de la primera imagen visible dentro de `sel` (con su tamaño en pantalla).
SRC_JS = r"""(sel)=>{const im=[...document.querySelectorAll(sel+' img')].find(i=>{const r=i.getBoundingClientRect(),q=getComputedStyle(i);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'});
 if(!im)return null;const r=im.getBoundingClientRect();return {src:im.getAttribute('src')||'',ancho:Math.round(r.width*10)/10,alto:Math.round(r.height*10)/10}}"""
PREP = "(t)=>{loadDemo('base');S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,progress:1};save(true);tab=t;render();window.scrollTo(0,0)}"

LUGARES = [  # (nombre, cómo llegar, selector, clave, viejo o nuevo)
    ('bienvenida_paso4', "()=>{S.onboarded=false;onbStep=5;onbData.debt=1500000;onbData.pay=100000;onbData.sal=600000;render();window.scrollTo(0,0)}", '.onb-hg', 'hourglass', VIEJO),
    ('hoja_por_dia', '()=>shPerDay()', '#sheet .card-art', 'wallet', VIEJO),
    ('hoja_mover', '()=>shMove()', '#sheet .card-art', 'coins_move', MONEDAS),   # v7.101 · 6ba.8 7: las monedas (antes la billetera de la v7.66.1); wallet_mini se queda en Por día y lo básico
    ('hoja_basicos', '()=>shEss()', '#sheet .card-art', 'wallet', VIEJO),
    # v7.114 · spec 6bq.5b 6 (M5-1) y 5 (M5-2): estas dos tarjetas van sin dibujo (None). Antes: las matas de 6r.10 y la repisa de 6r.7
    ('deudas_total', "()=>{tab='debts';render();window.scrollTo(0,0)}", '#totalCard', 'deudas', None),
    ('tuplata_te_queda', "()=>{tab='savings';render();window.scrollTo(0,0)}", '#moneyCard', 'wallet', None),
]
# La tarjeta se ve y tiene texto (control de «sin dibujo»: sin tarjeta tampoco habría imagen)
CARTA_JS = r"""(sel)=>{const c=document.querySelector(sel);if(!c)return null;const r=c.getBoundingClientRect(),q=getComputedStyle(c);
 return {se_ve:r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&r.top<innerHeight&&r.bottom>0,texto:String(c.innerText||'').replace(/\s+/g,' ').trim().slice(0,60)}}"""


async def en_pantalla(R, nueva):
    for tema, hora in (('light', 'day'), ('dark', 'night')):
        for nm, ir, sel, clave, ref in LUGARES:
            ctx, pg, errs = await nueva(W=390, H=844, est=EST(theme=tema))
            await pg.evaluate(PREP, 'savings'); await esperar(pg, 600)
            await pg.evaluate(ir); await esperar(pg, 900)
            m = await pg.evaluate(SRC_JS, sel)
            k = f'{nm}_{hora}'
            if ref is None:   # v7.114 · spec 6bq.5b 5 y 6: sin dibujo
                c = await pg.evaluate(CARTA_JS, sel)
                R[f'info_{k}'] = {'tarjeta': c, 'imagen_visible': [m['ancho'], m['alto']] if m else None}
                R[f'ok_control_{k}_la_tarjeta_se_ve_con_texto'] = bool(c and c['se_ve'] and len(c['texto']) >= 10)
                R[f'ok_{k}_sin_dibujo_6bq5b'] = m is None
                R[f'errores_{k}'] = errs
                await ctx.close()
                continue
            R[f'ok_control_{k}_hay_imagen'] = bool(m and m['src'])
            h = md5(m['src']) if m else ''
            cual = next((f'{c}_{x}_{"v7661" if r is VIEJO else "v7664" if r is MATAS else "v7101" if r is MONEDAS else "v7662"}' for r in (VIEJO, NUEVO, MATAS, MONEDAS) for c in r for x in r[c] if r[c][x] == h), 'otra')
            R[f'info_{k}'] = {'md5': h, 'es': cual, 'tamano': [m['ancho'], m['alto']] if m else None}
            que = 'el_de_la_v7661' if ref is VIEJO else 'las_matas_6r10' if ref is MATAS else 'las_monedas_6ba8' if ref is MONEDAS else 'el_de_6r7'
            R[f'ok_{k}_{clave}_{que}'] = h == ref[clave][hora]
            R[f'errores_{k}'] = errs
            await ctx.close()


async def caso(nueva):
    R = {}
    sin_pantalla(R)
    await en_pantalla(R, nueva)
    return R


if __name__ == '__main__':
    solo_este('k14-arte-chico', caso)
