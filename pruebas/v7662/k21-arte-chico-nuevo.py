"""k21-arte-chico-nuevo · spec 6r.17 (v7.66.8): el arte chico nuevo, sin sombra (ARTE-CHICO, Wilmer 27 oct), en las seis claves.

Qué mide.
Sin pantalla (el mapa WEBP de index.html):
  - cada clave (mug, tendedero, envelope, receipt, cards, lamp), de día y de noche, es 1200 × 900 RGBA y es el PNG aprobado de
    arte/aprobadas/arte-chico-v7668/ (diferencia media por canal, con el color multiplicado por la transparencia, ≤ 1,5 sobre 255 contra el PNG llevado a 1200 × 900, y menor que contra el PNG del otro tema);
  - control: el día y la noche de cada PNG son distintos entre sí por más de 1,5 (así «el del tema» mide algo);
  - las otras 58 claves (sin `calendar`, que cambia su noche en 6r.18 y mide k22, ni `coins_move`, nueva en la v7.101, 6ba.8 7) son las de la v7.66.7 (7b966da): md5 del JSON ordenado anotado aquí (la prueba no lee git).
En pantalla (datos de EST, 440 × 956, de día y de noche): en cada lugar que usa la clave, la imagen visible es la del PNG aprobado del tema
(se decodifica el src que muestra la app y se compara con el PNG, no con el mapa):
  taza: consejo de Hoy después de «Ya pagué» (#tipCard) · libreta: hoja «Debés en total» · sobre: hoja de cada deuda · recibos: tarjeta y hoja
  de los gastos del año · tarjetas: hoja de las cuotas, tarjeta «Armá tu plan» de Deudas y paso 0 de Armá tu plan · tenis: «Cuánto del camino llevás».
Con la v7.66.7 (7b966da) falla: las seis claves tienen el dibujo de antes.
v7.114 · spec 6bq.5b 5 (M5-2, Wilmer 11 nov: Tu plata sin dibujos): en la tarjeta de los gastos del año (#yearlyCard) los recibos ya no se ven; se pide
eso (la imagen no ocupa lugar en pantalla) y que la tarjeta sí se vea. Los recibos siguen en la hoja del gasto del año, que se mide igual que antes.
Escrita por quien construye (regla 12): lo esperado sale de los PNG que eligió Wilmer, no del mapa de la app.
"""
import base64, hashlib, io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import carpeta_app, esperar, mapa_webp, solo_este, EST, RAIZ  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

ARTE = os.path.join(RAIZ, 'arte', 'aprobadas', 'arte-chico-v7668')
PIEZAS = {'mug': 'mug-A_peltre', 'tendedero': 'tendedero-A_libreta', 'envelope': 'envelope-A_estado', 'receipt': 'receipt-B_clip',
          'cards': 'cards-D_lista', 'lamp': 'lamp-B_tenis'}
OTRAS_MD5 = 'ce3ee4e74bfc6ee740827564985fd10f'   # v7.81 · 81-Q5 quita `window` (no la usaba nadie): las 58 claves de la v7.66.7 (7b966da) sin `window`, sacado de ese commit; antes 'e337b6719fa8ac3022a8ae2e46b52540' con 59. Las 58 claves que no son de 6r.17 ni `calendar` (6r.18 cambia su noche; la mide k22), en la v7.66.7 (7b966da)
TOPE = 1.5   # medido con la v7.66.8: el propio da 0,40–0,96; el del otro tema, 2,29–3,52; la v7.66.7, más de 20
_PNG = {}


def png(clave, hora):
    k = (clave, hora)
    if k not in _PNG:
        im = Image.open(os.path.join(ARTE, f'{PIEZAS[clave]}-{"dia" if hora == "day" else "noche"}.png')).convert('RGBA')
        _PNG[k] = np.asarray(im.convert('RGBa').resize((1200, 900), Image.LANCZOS).convert('RGBA'), float)
    return _PNG[k]


def de_uri(uri):
    try:
        im = Image.open(io.BytesIO(base64.b64decode(uri.split(',', 1)[1])))
        return im.size, im.mode, np.asarray(im.convert('RGBA'), float)
    except Exception:
        return None, None, None


def dif(a, b):
    """Diferencia media por canal con el color multiplicado por la transparencia (lo invisible no cuenta)."""
    if a is None or b is None or a.shape != b.shape:
        return 999.0
    pm = lambda x: np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)
    return float(np.abs(pm(a) - pm(b)).mean())


LUGARES = [
    ('mug', 'consejo_hoy', "()=>{justPaid=true;tab='today';render(true);}", '#tipCard .card-art img'),
    ('tendedero', 'debes_en_total', "()=>shTotal()", '#sheetBody .card-art img'),
    ('envelope', 'hoja_deuda', "()=>shHist(S.debts[0].id)", '#sheetBody .card-art img'),
    ('receipt', 'tarjeta_gastos_del_ano', "()=>{tab='savings';render(true);}", '#yearlyCard .card-art img'),
    ('receipt', 'hoja_gasto_del_ano', "()=>shYearlyView(S.yearly[0].id)", '#sheetBody .card-art img'),
    ('cards', 'hoja_cuotas', "()=>{S.debts.push({id:'q9',name:'Zapatos',type:'cuotas',balance:30000,apr:0,min:10000,due:10,ins:0});save(true);shCuotas();}", '#sheetBody .card-art img'),
    ('cards', 'tarjeta_arma_tu_plan', "()=>{S.planDone=false;save(true);tab='debts';render(true);}", '#wizBanner .card-art img'),
    ('cards', 'paso_0_arma_tu_plan', "()=>{S.planDone=false;save(true);wizOpen();wiz.step=0;render(true);}", '.onb.wiz .onb-art img'),
    ('lamp', 'camino', "()=>shWay()", '#sheetBody .card-art img'),
]
SIN_DIBUJO = {'tarjeta_gastos_del_ano': '#yearlyCard'}   # v7.114 · spec 6bq.5b 5 (M5-2): lugar → la tarjeta que sigue, sin su dibujo
SRC = "(sel)=>{const e=document.querySelector(sel);if(!e)return null;const r=e.getBoundingClientRect(),q=getComputedStyle(e),sh=document.getElementById('sheet');return {src:e.currentSrc||e.src,ver:r.width>20&&r.height>15&&q.visibility==='visible'&&q.display!=='none',full:!!e.closest('#sheet')&&sh.classList.contains('full')}}"


def sin_pantalla(R):
    mapa = mapa_webp(os.path.join(carpeta_app(), 'index.html')) or {}
    for clave in PIEZAS:
        for hora in ('day', 'night'):
            k = f'{clave}_{hora}'
            tam, modo, arr = de_uri((mapa.get(clave) or {}).get(hora, ''))
            d = dif(arr, png(clave, hora))
            R[f'info_mapa_{k}'] = {'tam': tam, 'modo': modo, 'dif_con_el_png': round(d, 2)}
            R[f'ok_mapa_{k}_1200x900_rgba'] = tam == (1200, 900) and modo == 'RGBA'
            R[f'ok_mapa_{k}_es_el_aprobado'] = d <= TOPE and d < dif(arr, png(clave, 'night' if hora == 'day' else 'day'))
        R[f'ok_control_{clave}_dia_y_noche_distintos'] = dif(png(clave, 'day'), png(clave, 'night')) > TOPE
    otras = {k: v for k, v in mapa.items() if k not in PIEZAS and k not in ('calendar', 'window', 'coins_move') and not k.startswith('pila_')}   # v7.101 · spec 6ba.8 7: `coins_move` (las monedas de «Qué podés mover», día y noche) es una clave nueva y no era de la v7.66.7; las 58 de antes siguen igual (el md5 no cambia)   # v7.91 · spec 6ai.3 y 6ai.5 (16 dibujos de la pila) y 6am: las claves pila_* son nuevas y no eran de la v7.66.7
    R['ok_window_quitada_81q5'] = 'window' not in mapa
    R['ok_coins_move_nueva_dia_y_noche'] = all((mapa.get('coins_move') or {}).get(h, '').startswith('data:') for h in ('day', 'night'))   # v7.101 · 6ba.8 7: la clave nueva está, con su día y su noche (k14 mira que sea la de la hoja)
    R['info_otras_claves'] = len(otras)
    R['ok_otras_58_claves_sin_cambios'] = hashlib.md5(json.dumps(otras, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest() == OTRAS_MD5


async def caso(nueva):
    R = {}
    sin_pantalla(R)
    for tema, hora in (('light', 'day'), ('dark', 'night')):
        for clave, lugar, abre, sel in LUGARES:
            k = f'{lugar}_{"dia" if tema == "light" else "noche"}'
            ctx, pg, errs = await nueva(W=440, H=956, est=EST(theme=tema))
            await pg.evaluate("()=>{tab='today';render(true);}"); await esperar(pg, 300)
            await pg.evaluate(abre); await esperar(pg, 700)
            m = await pg.evaluate(SRC, sel)
            arr = de_uri(m['src'])[2] if m and m.get('src', '').startswith('data:') else None
            d = dif(arr, png(clave, hora))
            d_otro = dif(arr, png(clave, 'night' if hora == 'day' else 'day'))
            R[f'info_{k}'] = {'clave': clave, 'hay': bool(m), 'dif_con_el_png': round(d, 2), 'dif_con_el_otro_tema': round(d_otro, 2)}
            # v7.86 · spec 6af: en una pantalla completa el dibujo de arriba ya no se ve (Wilmer, tarjeta 1 nov 00:17:34Z); el archivo sigue siendo el aprobado
            if lugar in SIN_DIBUJO:   # v7.114 · spec 6bq.5b 5: en Tu plata la tarjeta va sin dibujo
                R[f'ok_{k}_no_se_ve_6bq5b'] = bool(m) and not m['ver']
                R[f'ok_control_{k}_la_tarjeta_se_ve'] = await pg.evaluate("(s)=>{const c=document.querySelector(s);if(!c)return false;const r=c.getBoundingClientRect();return r.width>100&&r.height>40&&getComputedStyle(c).display!=='none'&&String(c.innerText||'').trim().length>=10}", SIN_DIBUJO[lugar])
            else:
                R[f'ok_control_{k}_se_ve'] = bool(m) and (m['ver'] != m['full'])
            R[f'ok_{k}_es_el_aprobado_del_tema'] = d <= TOPE and d < d_otro
            R[f'errores_{k}'] = errs
            await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k21-arte-chico-nuevo', caso)
