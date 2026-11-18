"""emoji.py · prueba independiente de la v7.89 (spec «## 6ac, v7.89 (1 nov) · Cada grupo del PRO puede llevar un emoji, con un selector que se
desliza», con 6ac.1 y 6ac.3; incluye el cambio de 4879fedf: el emoji de «Otro emoji» entra a la fila justo después del «?», en el centro y escogido).

Regla 12: la escribió un agente que NO construye la v7.89, solo desde el texto de 6ac, sin leer el código nuevo. Lo que se usa de la app está en
_e789.py (lo que ya existía en la v7.88 para llegar a las hojas, S.pro.grp[i].e y las claves de 6ac.1).

Casos (uno por función; SOLO=e03 o SOLO=e03-guardar corre uno, o varios con coma). Cada caso imprime una línea JSON (ok_* booleanos, info_*,
errores_*, _resultado, _comprobaciones); al final un resumen y `assert`.
  e01-sin-emoji     6ac.3 viñeta 1 · sin emoji, Tu plata y la hoja del grupo iguales a la v7.88 (puntito); «Cuánto va a cada grupo» y la hoja
                    de color con «?» en los 5 círculos, blanco y en negrita; la fila empieza con «?» en el centro (también con grupos sin la clave e).
  e02-deslizar      viñeta 2 · la fila (21 botones en el orden de 6ac 5), de borde a borde de la hoja, círculo fijo del color del grupo detrás de los
                    emojis (se mira en píxeles), imán (scroll-snap), bordes que se desvanecen; deslizar con el dedo hasta 🍦: con el dedo
                    todavía abajo el círculo violeta de arriba y la muestra ya dicen lo del centro; al soltar, 🍦 en el centro y escogido, los otros
                    cuatro con «?», el del centro más grande, el «?» de la fila en --muted; soltar entre dos emojis termina con uno en el centro;
                    deslizar hasta «?» lo quita; tocar 🏠 lo lleva al centro y lo escoge.
  e03-guardar       viñeta 3 · «Listo» lo pone en el círculo de «Cuánto va a cada grupo» (S no cambia); «Guardar» lo guarda en S.pro.grp[i].e y en
                    localStorage; se ve en los 3 lugares (cajita de Tu plata, título de la hoja del grupo, #bgCSample) y en los círculos; sobrevive
                    a recargar; el archivo de «Descargar respaldo» lo lleva; deslizar a «?» y guardar lo quita; salir sin «Guardar» no lo guarda.
  e04-otro          viñeta 4 · «Otro emoji»: campo entre la fila chica y el selector con bg_emo_f; acepta 🦜 (entra a la fila después del «?», en el
                    centro y escogido, y la hoja se vuelve a pintar sin el campo, 6ac.2; se guarda y vuelve a salir al abrir); rechaza «a», «12»,
                    «🦜🦜», «<b>», «©» y «™» (se sacude) y vacío sin cambiar el emoji; si se escoge otro y se cierra la hoja, al volver 🦜 ya no
                    está; acepta 1️⃣ y 👍🏽 (6ac.2).
  e05-archivo       viñeta 5 · restaurar un archivo con e = <img>, «ab», «🦜🦜», 7 y {}: entra, grupos sin emoji, sin HTML; con 🦜 entra con 🦜;
                    lo mismo guardado en el teléfono (regla 6); la v7.88 (V788) abre esos archivos sin errores.
  e06-ejemplo-borrar viñeta 6 · «Datos de ejemplo» y «Borrar todo» dejan los grupos sin emoji («Datos de ejemplo» conserva nombres y colores, 6ac.2).
  e07-lector        viñeta 7 · nombres de los botones (el emoji; «Sin emoji» / «No emoji»), aria-pressed solo en el escogido; Tab entra a la fila;
                    flechas izquierda y derecha mueven el escogido (ES y EN).
  e08-anchos        viñeta 8 · textos de 6ac.1 en I18N (ES y EN) y paridad de claves; en pantalla; a 320, 390 y 440, de día y de noche, ES y EN:
                    la página no se desliza de lado (tampoco con la fila al final), nada se sale ni se corta (Tu plata, «Cuánto va a cada
                    grupo», la hoja de color con y sin «Otro emoji», la hoja del grupo), la fila chica en un renglón. Con la letra angosta también
                    (FONTCONFIG_FILE=$PWD/letra-angosta.conf desde pruebas/).
  e09-colores       6ac 2 · dos grupos con el mismo color: el círculo muestra el del grupo que se edita si es el suyo, si no el primero en el orden
                    de D1; un color que nadie usa queda vacío; tocar otro color arriba cambia el color del círculo del centro sin perder el emoji.
  e10-movimiento    6ac «Reducir movimiento» · con reducir movimiento, tocar un emoji (🍚) salta directo y el del centro no cambia de tamaño; sin
                    reducir, el del centro se ve más grande.
  e11-otro-de-la-fila 6ac.2 · un emoji que ya está en la fila (🏠) escrito en «Otro emoji»: el campo se cierra, nada editable queda con el foco,
                    «Otro emoji» sin aria-expanded="true", 🏠 en el centro y escogido, la fila con los 21 de siempre; a 320 y 390, ES y EN.
  Todos: sin errores de consola ni de página (viñeta 10). Viñeta 9 («falla con la v7.88»): se corre con APP=<v7.88>; está en LEEME.md.
  Las pruebas viejas de la viñeta 10 (v780, v770, v787/gratis.py, botonestest, margenestest) se corren con viejas.sh.

SUPUESTOS sobre la app (lo que quien construye tiene que cumplir; 6ac no nombra clases nuevas):
  S1 · La fila es el elemento de #sheet con overflow-x auto o scroll cuyos botones (button o [role=button], sin contar botones dentro de otros)
       son 21 o 22 y dicen, por textContent, «?» primero y después los 20 de 6ac 5 en ese orden (con 🦜 de «Otro emoji»: «?», 🦜, los 20).
       El «?» del botón es el texto «?» (U+003F); los emojis se comparan sin U+FE0F.
  S2 · «En el centro» = el botón cuyo centro está más cerca del centro horizontal de la fila, a 2 px o menos. «Escogido» = ese botón con
       aria-pressed="true", y ningún otro con "true".
  S3 · El círculo fijo es un elemento de la hoja (no un botón, ni dentro de uno, ni .bg-ci), redondo, con fondo, centrado (±3 px) en la fila, o un
       ::before/::after de la fila o de hasta 3 de sus padres. Sus píxeles: en el anillo al 44 % del diámetro, el color --g-<color> del grupo
       (±16 por canal); con un emoji en el centro, más del 30 % del centro no es de ese color (el emoji va encima); con «?», hay blanco.
  S4 · Los 5 círculos de arriba siguen siendo .bg-c[data-c=<color>] con .bg-ci adentro; lo de adentro (emoji, «?» o nada) es el textContent de
       .bg-ci. En «Cuánto va a cada grupo», el textContent de .bg-cbtn[data-g]. El «?» es blanco (rgb 255,255,255) y de peso 600 o más (el
       elemento más chico que tiene el texto).
  S5 · Con emoji, el textContent de la etiqueta (.eyebrow de la cajita de Tu plata #bgC_<grupo> y de la cajita de #bgCSample; el h3 de #sheetBody
       en la hoja del grupo) es el emoji y el nombre (sin contar espacios), en un renglón (el emoji a la izquierda del primer pedazo del nombre y a su
       altura, medido con Range.getClientRects; el nombre largo puede seguir en el renglón de abajo), y no hay puntito visible (un elemento de 4 a 14 px, redondo, con fondo
       y sin texto). Sin emoji, el puntito con el color del grupo.
  S6 · «Emoji · deslizá» es un elemento con ese texto exacto; «Otro emoji» es un button (o [role=button] o a) con ese texto exacto; al tocarlo
       aparece un campo (input, textarea o [contenteditable=true]) visible en #sheet. Lo que se escribe se prueba con fill() (evento input) y un
       evento change después. «Se sacude» = el campo o algo que lo envuelve recibe la clase shake (como input.shake de la app) o empieza una
       animación con «shake» en el nombre.
  S7 · Deslizar = toques de verdad por CDP (Input.dispatchTouchEvent: touchStart, 12 touchMove, touchEnd) en Chromium; tocar = touchscreen.tap en
       el botón donde se ve, sin desplazar la fila antes. Salir sin guardar = el botón de atrás (historial), como el gesto del iPhone.
  S8 · «Más grande» = el texto del botón del centro mide (alto del Range del texto, con transform) un 4 % más que el de un emoji vecino; con
       reducir movimiento, entre 0,97 y 1,03 veces. «Salta directo» = desde el click del toque (fase de captura) hasta el primer cuadro
       (requestAnimationFrame) con el emoji a 2 px o menos del centro pasan menos de 80 ms (unos 5 cuadros a 60 Hz; un deslizamiento suave del
       navegador tarda cientos de ms). Se mide dentro de la página, con performance.now(); sin reducir movimiento solo se informa
       (info_no-preference_ms_hasta_el_centro), porque 6ac no dice cuánto tiene que tardar.
  S9 · «De borde a borde de la hoja» = la fila empieza a 2 px o menos del borde izquierdo de #sheet y termina a 2 px o menos del derecho.
       «Los bordes se desvanecen» = mask-image con gradiente en la fila o hasta 2 de sus padres, o un elemento con gradiente sobre cada borde.
       «Imán» = scroll-snap-type con x (o inline o both) y scroll-snap-align center en cada botón (o en lo que lo envuelve).
  S10 · Sin emoji = S.pro.grp[i].e vacío o sin la clave. Un archivo con e malo se acepta (S.name del archivo queda puesto).
  S11 · «Datos de ejemplo» = Ajustes › Más › [data-action=demo-load][data-k=base]; «Borrar todo» = [data-action=reset]; cada uno con #confirmYes.
       Después de «Datos de ejemplo» «Cuánto va a cada grupo» se abre desde #view [data-action=bg-split] o #bgEdit (o, si no hay, shBgSplit()).
  S13 · «La página no se desliza de lado» = el documento no es más ancho que la pantalla, scrollX = 0, #sheet y #sheetBody no se pueden deslizar de
       lado (si tienen overflow-x auto o scroll, no son más anchos que lo suyo) y su scrollLeft es 0, también después de mover la fila al final
       y de arrastrar el dedo de lado sobre el título. «Nada se sale ni se corta» = ningún elemento visible de la hoja (salvo lo de adentro de la
       fila y lo de 2 px o menos, que es para el lector) sale de 0..ancho, y ningún texto sin hijos se corta (scrollWidth > clientWidth sin «…»).
  S12 · e07: el nombre accesible se lee del árbol del lector (aria_snapshot de Playwright: «- button "🏠"», «[pressed]»). Tab desde «Otro emoji»
       deja el foco dentro de la fila (o en la fila).

No comprobado en iPhone ni Safari (WebKit no está en el contenedor): el imán y el deslizamiento con el dedo de verdad, el dibujo de los emojis de
Apple y VoiceOver se miran en el teléfono (6ac.4).

Uso (desde la raíz del repo):
  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python pruebas/v789/emoji.py [carpeta-de-la-app]    # APP=carpeta también
  SOLO=e04 ... ; V788=<carpeta app de la v7.88> para e01 y e05. La v7.88 es app/ de proto/v788 @ 1aa53ed6; sin V788 se usa
  /tmp/claude-0/w788-fin/app o se saca con `git archive 1aa53ed6 app` del repo; si no se puede, e01 y e05 fallan (ok_*v788_disponible).
"""
import asyncio, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from _e789 import *  # noqa: E402,F401,F403
from _e789 import (abrir, est, grp_con, T, F, FILA, LISTA, IDS, COLOR_DE_FABRICA, NOMBRE, NOMBRE_CLAVE, ANCHOS, v788, recargar, tu_plata,  # noqa: E402
                   cerrar_hojas, abrir_split, abrir_color, listo, guardar, mas, confirmar, restaurar, grp_guardado, sin_emoji, deslizar, ir_a,
                   tocar_boton, fila, arriba, circulos_split, muestra, titulo_hoja, cajita_plata, fuera, color_de, rgb, cerca, es_blanco,
                   pixeles_centro, ok, correr, esperar, KEY_POR_DEFECTO, grp_de, MAQUETA_A)


def nombre(D, lang, g):
    return NOMBRE['es'][g] if lang == 'es' else D['en'].get(NOMBRE_CLAVE[g])


async def dicc(pg):
    return await pg.evaluate("()=>JSON.parse(JSON.stringify({es:I18N.es,en:I18N.en}))")


def de(arr, c):
    return next((x for x in (arr or []) if x.get('c') == c), None)


def de_g(arr, g):
    return next((x for x in (arr or []) if x.get('g') == g), None)


def linea_es(lab, *partes):
    return lab is not None and F(lab.get('linea')) == F(''.join(partes)) and lab.get('renglon') is True


def quieta(x):
    """La página y la hoja no se deslizan de lado y nada se sale ni se corta (S13)."""
    return not x['bad'] and x['doc'] <= x['cw'] and x['sx'] == 0 and x['sheet'] <= 0 and x['sheetBody'] <= 0 and x['movido'] == 0


def interrogacion_ok(x):
    """El «?» escrito, blanco y en negrita."""
    return x is not None and x.get('t') == '?' and es_blanco(x.get('color')) and (x.get('peso') or 0) >= 600


async def escogido(pg):
    """(texto del botón del centro, dx, índices con aria-pressed=true, fila)."""
    f = await fila(pg)
    if not f['ok']:
        return None, None, [], f
    return f['botones'][f['centro']]['t'], f['dx'], f['pressed'], f


def centro_ok(f, emoji):
    if not f or not f.get('ok'):
        return False
    i = next((k for k, b in enumerate(f['botones']) if F(b['t']) == F(emoji)), None)
    return i is not None and f['centro'] == i and abs(f['dx']) <= 2 and f['pressed'] == [i]


async def estado_arriba(pg, color, esperado, otros='?'):
    """El círculo `color` dice `esperado` y los otros cuatro dicen `otros`."""
    a = await arriba(pg)
    x = de(a, color)
    resto = [y for y in a if y.get('c') != color]
    return (x is not None and F(x.get('t')) == F(esperado) and len(resto) == 4 and all(F(y.get('t')) == F(otros) for y in resto)), a


# ================================================================ e01
async def e01(b):
    R = {}
    for forma in ('sin_clave', 'vacio'):
        e = est(grp_con(sin_clave=(forma == 'sin_clave')))
        ctx, pg, errs = await abrir(b, est_=e)
        ref = None
        V788 = v788()
        ok(R, f'{forma}_v788_disponible', V788 is not None, 'sin la v7.88: poné V788=<carpeta app de proto/v788 @ 1aa53ed6> (ver LEEME.md)')
        if V788:
            ctx8, p8, errs8 = await abrir(b, est_=e, carpeta=V788)
            ref = {}
            await tu_plata(p8)
            for g in IDS:
                ref[g] = await cajita_plata(p8, g)
                await p8.click(f'#bgC_{g}'); await esperar(p8, 600)
                ref['h_' + g] = await titulo_hoja(p8)
                await cerrar_hojas(p8); await tu_plata(p8)
            await abrir_split(p8); await abrir_color(p8, 'gustos')
            ref['muestra'] = await muestra(p8)
            await ctx8.close()
        R[f'info_{forma}_v788'] = ('comparado con ' + V788) if ref else 'sin la v7.88: además de fallar ok_*_v788_disponible, se compara solo con lo escrito en 6ac (puntito y nombre)'
        await tu_plata(pg)
        for g in IDS:
            c = await cajita_plata(pg, g)
            col = rgb(await color_de(pg, COLOR_DE_FABRICA[g]))
            bien = c is not None and len(c['puntitos']) == 1 and cerca(rgb(c['puntitos'][0]), col, 2) and F(c['linea']) == F(NOMBRE['es'][g]) and '?' not in c['todo']
            if ref:
                bien = bien and c['linea'] == ref[g]['linea'] and c['todo'] == ref[g]['todo'] and c['puntitos'] == ref[g]['puntitos']
            ok(R, f'{forma}_tu_plata_{g}_como_v788', bien, [c, ref and ref[g]])
            await pg.click(f'#bgC_{g}'); await esperar(pg, 600)
            h = await titulo_hoja(pg)
            bien = h is not None and len(h['puntitos']) == 1 and F(h['linea']) == F(NOMBRE['es'][g])
            if ref:
                bien = bien and h['linea'] == ref['h_' + g]['linea'] and h['puntitos'] == ref['h_' + g]['puntitos']
            ok(R, f'{forma}_hoja_{g}_como_v788', bien, [h, ref and ref['h_' + g]])
            await cerrar_hojas(pg); await tu_plata(pg)
        await abrir_split(pg)
        cs = await circulos_split(pg)
        ok(R, f'{forma}_split_5_con_interrogacion', len(cs) == 5 and all(interrogacion_ok(x) for x in cs), cs)
        cols = {g: rgb(await color_de(pg, COLOR_DE_FABRICA[g])) for g in IDS}
        ok(R, f'{forma}_split_circulos_del_color', len(cs) == 5 and all(cerca(rgb(x['bg']), cols.get(x['g']), 2) for x in cs), [cs, cols])
        await abrir_color(pg, 'gustos')
        a = await arriba(pg)
        ok(R, f'{forma}_color_5_con_interrogacion', len(a) == 5 and all(interrogacion_ok(x) for x in a), a)
        m = await muestra(pg)
        violeta = rgb(await color_de(pg, 'violeta'))
        bien = m is not None and len(m['puntitos']) == 1 and cerca(rgb(m['puntitos'][0]), violeta, 2) and F(m['linea']) == F('Gustitos') and '?' not in m['linea']
        if ref:
            bien = bien and m['linea'] == ref['muestra']['linea'] and m['puntitos'] == ref['muestra']['puntitos']
        ok(R, f'{forma}_muestra_con_puntito', bien, [m, ref and ref['muestra']])
        t, dx, pr, f = await escogido(pg)
        ok(R, f'{forma}_fila_existe', f['ok'], f)
        ok(R, f'{forma}_fila_empieza_con_interrogacion_en_el_centro', centro_ok(f, '?'), f.get('ok') and {'t': t, 'dx': dx, 'pressed': pr})
        R[f'errores_{forma}'] = errs
        await ctx.close()
    return R


# ================================================================ e02
async def e02(b):
    R = {}
    ctx, pg, errs = await abrir(b, est_=est(grp_con()), movimiento='no-preference')
    await abrir_split(pg); await abrir_color(pg, 'gustos')
    f = await fila(pg)
    if not ok(R, 'fila_existe', f['ok']):
        R['errores'] = errs; await ctx.close(); return R
    ok(R, 'fila_21_en_orden', [F(x['t']) for x in f['botones']] == [F(x) for x in FILA], [x['t'] for x in f['botones']])
    ok(R, 'fila_de_borde_a_borde', f['rect']['l'] <= f['sheet']['l'] + 2 and f['rect']['r'] >= f['sheet']['r'] - 2, [f['rect'], f['sheet']])
    ok(R, 'fila_se_desliza', f['scrollMax'] > 0, f['scrollMax'])
    ok(R, 'iman_scroll_snap', any(a in (f['snap'] or '') for a in ('x', 'inline', 'both')) and all('center' in (s or '') for s in f['snapAlign']),
       [f['snap'], f['snapAlign']])
    ok(R, 'bordes_se_desvanecen', f['mask'] or f['capas'], [f['mask'], f['capas']])
    violeta = rgb(await color_de(pg, 'violeta'))
    ok(R, 'circulo_del_centro_existe', bool(f['circulo']), f['circulo'])
    if f['circulo']:
        ok(R, 'circulo_del_centro_violeta', cerca(rgb(f['circulo']['bg']), violeta, 3), [f['circulo'], violeta])
        px = await pixeles_centro(pg, violeta)
        ok(R, 'pixeles_circulo_violeta_y_interrogacion_blanca', px['anillo'] >= 5 and px['centro_blanco'] >= 0.03, px)
    q = f['botones'][0]
    ok(R, 'interrogacion_del_centro_blanca_negrita', es_blanco(q['color']) and q['peso'] >= 600, q)

    # deslizar hasta 🍦 con el dedo; con el dedo abajo se lee lo que está en el centro, el círculo violeta y la muestra
    async def leer():
        t, dx, pr, f2 = await escogido(pg)
        return {'centro': t, 'dx': dx, 'arriba': await arriba(pg), 'muestra': await muestra(pg)}
    llego, antes = await ir_a(pg, '🍦', leer_antes=leer)
    ok(R, 'deslizar_llega_a_helado', llego)
    if antes:
        c = antes['centro']; v = de(antes['arriba'], 'violeta')
        ok(R, 'en_vivo_circulo_violeta_dice_lo_del_centro', c is not None and v is not None and F(v['t']) == F(c) and c != '?', antes)
        ok(R, 'en_vivo_muestra_dice_lo_del_centro', c is not None and antes['muestra'] is not None and F(antes['muestra']['linea']).startswith(F(c)) and c != '?', antes)
    t, dx, pr, f = await escogido(pg)
    ok(R, 'helado_en_el_centro_y_escogido', centro_ok(f, '🍦'), {'t': t, 'dx': dx, 'pressed': pr})
    bien, a = await estado_arriba(pg, 'violeta', '🍦')
    ok(R, 'arriba_violeta_helado_otros_cuatro_interrogacion', bien and all(interrogacion_ok(x) for x in a if x['c'] != 'violeta'), a)
    m = await muestra(pg)
    ok(R, 'muestra_helado_sin_puntito', linea_es(m, '🍦', 'Gustitos') and m['puntitos'] == [], m)
    if f['ok'] and f['centro'] >= 0:
        i = f['centro']; vecino = f['botones'][i - 1] if i - 1 > 0 else f['botones'][i + 1]
        cen = f['botones'][i]
        ok(R, 'el_del_centro_mas_grande', cen['txt_h'] >= vecino['txt_h'] * 1.04 or cen['txt_w'] >= vecino['txt_w'] * 1.04, [cen, vecino])
        ok(R, 'interrogacion_fuera_del_centro_en_muted', cerca(rgb(f['botones'][0]['color']), rgb(f['muted']), 2), [f['botones'][0]['color'], f['muted']])
    if f['circulo']:
        px = await pixeles_centro(pg, violeta)
        ok(R, 'pixeles_el_emoji_va_encima_del_circulo', px['anillo'] >= 5 and px['centro_no_color'] >= 0.3, px)
    # soltar entre dos emojis: termina con uno en el centro (imán)
    f = await fila(pg)
    paso = abs(f['botones'][2]['cx'] - f['botones'][1]['cx'])
    await deslizar(pg, paso * 1.4)
    t, dx, pr, f = await escogido(pg)
    ok(R, 'soltar_entre_dos_queda_uno_en_el_centro', t is not None and abs(dx) <= 2 and pr == [f['centro']], {'t': t, 'dx': dx, 'pressed': pr, 'paso': paso})
    bien, a = await estado_arriba(pg, 'violeta', t or '·')
    ok(R, 'soltar_entre_dos_arriba_dice_el_del_centro', bien, a)
    # deslizar hasta «?» lo quita
    llego, _ = await ir_a(pg, '?')
    t, dx, pr, f = await escogido(pg)
    ok(R, 'deslizar_a_interrogacion', llego and centro_ok(f, '?'), {'t': t, 'dx': dx, 'pressed': pr})
    bien, a = await estado_arriba(pg, 'violeta', '?')
    ok(R, 'interrogacion_arriba_violeta_vuelve_a_interrogacion', bien and interrogacion_ok(de(a, 'violeta')), a)
    m = await muestra(pg)
    ok(R, 'interrogacion_muestra_vuelve_al_puntito', m is not None and F(m['linea']) == F('Gustitos') and len(m['puntitos']) == 1 and cerca(rgb(m['puntitos'][0]), violeta, 2), m)
    # tocar 🏠 (se ve al lado del «?») lo lleva al centro y lo escoge
    toco = await tocar_boton(pg, '🏠')
    await esperar(pg, 1200)
    t, dx, pr, f = await escogido(pg)
    ok(R, 'tocar_casa_lo_lleva_al_centro_y_lo_escoge', toco and centro_ok(f, '🏠'), {'toco': toco, 't': t, 'dx': dx, 'pressed': pr})
    bien, a = await estado_arriba(pg, 'violeta', '🏠')
    ok(R, 'tocar_casa_arriba', bien, a)
    m = await muestra(pg)
    ok(R, 'tocar_casa_muestra', linea_es(m, '🏠', 'Gustitos') and m['puntitos'] == [], m)
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ e03
async def lugares(pg, R, k, emoji, g='gustos', nombre_g='Gustitos'):
    """Los 3 lugares y los círculos con `emoji` (o sin emoji si emoji == '')."""
    await tu_plata(pg)
    c = await cajita_plata(pg, g)
    col = rgb(await color_de(pg, COLOR_DE_FABRICA[g]))
    if emoji:
        ok(R, f'{k}_tu_plata', linea_es(c, emoji, nombre_g) and c['puntitos'] == [], c)
    else:
        ok(R, f'{k}_tu_plata_puntito', c is not None and F(c['linea']) == F(nombre_g) and len(c['puntitos']) == 1 and cerca(rgb(c['puntitos'][0]), col, 2), c)
    otros = [await cajita_plata(pg, x) for x in IDS if x != g]
    ok(R, f'{k}_tu_plata_los_otros_con_puntito', all(o is not None and len(o['puntitos']) == 1 and '?' not in o['linea'] for o in otros), otros)
    await pg.click(f'#bgC_{g}'); await esperar(pg, 600)
    h = await titulo_hoja(pg)
    if emoji:
        ok(R, f'{k}_hoja_del_grupo', linea_es(h, emoji, nombre_g) and h['puntitos'] == [], h)
    else:
        ok(R, f'{k}_hoja_del_grupo_puntito', h is not None and F(h['linea']) == F(nombre_g) and len(h['puntitos']) == 1, h)
    await cerrar_hojas(pg)
    await abrir_split(pg)
    cs = await circulos_split(pg)
    x = de_g(cs, g)
    ok(R, f'{k}_circulo_split', x is not None and (F(x['t']) == F(emoji) if emoji else interrogacion_ok(x)), cs)
    await abrir_color(pg, g)
    m = await muestra(pg)
    if emoji:
        ok(R, f'{k}_muestra', linea_es(m, emoji, nombre_g) and m['puntitos'] == [], m)
    else:
        ok(R, f'{k}_muestra_puntito', m is not None and F(m['linea']) == F(nombre_g) and len(m['puntitos']) == 1, m)
    bien, a = await estado_arriba(pg, COLOR_DE_FABRICA[g], emoji or '?')
    ok(R, f'{k}_circulo_arriba', bien, a)
    t, dx, pr, f = await escogido(pg)
    ok(R, f'{k}_fila_abre_con_el_del_grupo_en_el_centro', centro_ok(f, emoji or '?'), {'t': t, 'dx': dx, 'pressed': pr})


async def e03(b):
    R = {}
    ctx, pg, errs = await abrir(b, est_=est(grp_con()))
    await abrir_split(pg); await abrir_color(pg, 'gustos')
    llego, _ = await ir_a(pg, '🍦')
    ok(R, 'llega_a_helado', llego)
    await listo(pg)
    cs = await circulos_split(pg)
    ok(R, 'listo_circulo_split_helado', F((de_g(cs, 'gustos') or {}).get('t')) == F('🍦') and all(interrogacion_ok(x) for x in cs if x['g'] != 'gustos'), cs)
    G = await grp_guardado(pg)
    ok(R, 'listo_no_guarda_todavia', G['ls'] is not None and all(sin_emoji(x['e']) for x in G['ls']), G)
    await guardar(pg)
    G = await grp_guardado(pg)
    ok(R, 'guardar_en_S_y_localStorage', all((x['e'] == '🍦') == (x['id'] == 'gustos') for x in (G['mem'] or [])) and all((x['e'] == '🍦') == (x['id'] == 'gustos') for x in (G['ls'] or [])) and bool(G['mem']), G)
    ok(R, 'los_otros_sin_emoji', all(sin_emoji(x['e']) for x in (G['ls'] or []) if x['id'] != 'gustos'), G)
    await lugares(pg, R, 'guardado', '🍦')
    await cerrar_hojas(pg)
    await recargar(pg)
    await lugares(pg, R, 'recargado', '🍦')
    await cerrar_hojas(pg)
    # el archivo de «Descargar respaldo» lo lleva
    await mas(pg)
    try:
        async with pg.expect_download(timeout=8000) as d:
            await pg.click('#sheet.open [data-action=backup]')
        dl = await d.value
        txt = open(await dl.path(), encoding='utf-8').read()
        j = json.loads(txt)
        gg = {x.get('id'): x.get('e') for x in ((j.get('pro') or {}).get('grp') or [])}
        ok(R, 'respaldo_lo_lleva', gg.get('gustos') == '🍦', gg)
    except Exception as ex:
        ok(R, 'respaldo_lo_lleva', False, 'sin descarga: ' + type(ex).__name__)
    await cerrar_hojas(pg)
    # deslizar a «?» y guardar lo quita
    await abrir_split(pg); await abrir_color(pg, 'gustos')
    llego, _ = await ir_a(pg, '?')
    ok(R, 'quitar_llega_a_interrogacion', llego)
    await listo(pg); await guardar(pg)
    G = await grp_guardado(pg)
    ok(R, 'quitar_guardado_sin_emoji', bool(G['ls']) and all(sin_emoji(x['e']) for x in G['ls']), G)
    await lugares(pg, R, 'quitado', '')
    await cerrar_hojas(pg)
    # salir sin «Guardar» no lo guarda
    await abrir_split(pg); await abrir_color(pg, 'gustos')
    llego, _ = await ir_a(pg, '🎉')
    ok(R, 'sin_guardar_llega_a_fiesta', llego)
    await listo(pg)
    cs = await circulos_split(pg)
    ok(R, 'sin_guardar_circulo_split_fiesta', F((de_g(cs, 'gustos') or {}).get('t')) == F('🎉'), cs)
    await cerrar_hojas(pg)
    G = await grp_guardado(pg)
    ok(R, 'sin_guardar_no_queda', bool(G['ls']) and all(sin_emoji(x['e']) for x in G['ls']) and all(sin_emoji(x['e']) for x in G['mem']), G)
    await tu_plata(pg)
    c = await cajita_plata(pg, 'gustos')
    ok(R, 'sin_guardar_tu_plata_puntito', c is not None and len(c['puntitos']) == 1 and '🎉' not in c['todo'], c)
    await abrir_split(pg)
    cs = await circulos_split(pg)
    ok(R, 'sin_guardar_split_vuelve_a_interrogacion', interrogacion_ok(de_g(cs, 'gustos')), cs)
    await cerrar_hojas(pg); await recargar(pg)
    G = await grp_guardado(pg)
    ok(R, 'sin_guardar_recargado_no_queda', bool(G['ls']) and all(sin_emoji(x['e']) for x in G['ls']), G)
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ e04
async def e04(b):
    R = {}
    ctx, pg, errs = await abrir(b, est_=est(grp_con()))
    await pg.evaluate("()=>window.__e789.sacudidas()")
    await abrir_split(pg); await abrir_color(pg, 'gustos')
    llego, _ = await ir_a(pg, '🍦')
    ok(R, 'llega_a_helado', llego)
    textos = {'b': T('es', 'bg_color_b'), 'l': T('es', 'bg_emo_l'), 'otro': T('es', 'bg_emo_otro'), 'f': T('es', 'bg_emo_f')}
    o = await pg.evaluate("(t)=>window.__e789.orden(t)", textos)
    ok(R, 'otro_emoji_es_boton', o['otro_es_boton'], o)
    ok(R, 'sin_campo_antes_de_tocar', o['n_campos'] == 0 and o['frase'] is None, o)
    if not o['otro_es_boton']:
        R['errores'] = errs; await ctx.close(); return R
    await pg.click('[data-e789k=otro]'); await esperar(pg, 600)
    o = await pg.evaluate("(t)=>window.__e789.orden(t)", textos)
    ok(R, 'campo_y_frase_aparecen', o['campo'] is not None and o['frase'] is not None, o)
    if o['campo'] is None:
        R['errores'] = errs; await ctx.close(); return R
    ok(R, 'campo_entre_la_fila_chica_y_el_selector', o['l'] is not None and o['fila'] is not None and o['l']['b'] <= o['campo']['t'] + 1 and o['campo']['b'] <= o['fila']['t'] + 1
       and o['l']['b'] <= o['frase']['t'] + 1 and o['frase']['b'] <= o['fila']['t'] + 1, o)

    async def escribir(v):
        o2 = await pg.evaluate("(t)=>window.__e789.orden(t)", textos)
        if o2['campo'] is None and o2['otro_es_boton']:   # 6ac.2: con un emoji válido la hoja se vuelve a pintar y el campo se cierra; se abre otra vez
            await pg.click('[data-e789k=otro]'); await esperar(pg, 500)
            await pg.evaluate("(t)=>window.__e789.orden(t)", textos)
        await pg.evaluate("()=>{const e=document.querySelector('[data-e789k=campo]');if(e)e.scrollIntoView({block:'center'})}")
        await pg.locator('[data-e789k=campo]').fill(v)
        await pg.evaluate("()=>{const e=document.querySelector('[data-e789k=campo]');if(e)e.dispatchEvent(new Event('change',{bubbles:true}))}")
        await esperar(pg, 500)
        await pg.evaluate("(t)=>window.__e789.orden(t)", textos)

    for v, k in (('a', 'letra'), ('12', 'numeros'), ('🦜🦜', 'dos_emojis'), ('<b>', 'html'), ('©', 'copyright_6ac2'), ('™', 'tm_6ac2'), ('', 'vacio')):
        n0 = await pg.evaluate("()=>window.__e789sh.n")
        await escribir(v)
        n1 = await pg.evaluate("()=>window.__e789sh.n")
        if k != 'vacio':
            ok(R, f'rechaza_{k}_se_sacude', n1 > n0, [n0, n1])
        bien, a = await estado_arriba(pg, 'violeta', '🍦')
        m = await muestra(pg)
        t, dx, pr, f = await escogido(pg)
        ok(R, f'rechaza_{k}_no_cambia', bien and linea_es(m, '🍦', 'Gustitos') and centro_ok(f, '🍦'), [a, m, t, pr])
        ok(R, f'rechaza_{k}_sin_html', await pg.evaluate("()=>!document.querySelector('#sheet .bg-ci b, #bgCSample b, #sheet .bg-c b')"))
    n0 = await pg.evaluate("()=>window.__e789sh.n")
    await escribir('🦜')
    n1 = await pg.evaluate("()=>window.__e789sh.n")
    ok(R, 'acepta_loro_sin_sacudir', n1 == n0, [n0, n1])
    bien, a = await estado_arriba(pg, 'violeta', '🦜')
    ok(R, 'acepta_loro_arriba', bien, a)
    m = await muestra(pg)
    ok(R, 'acepta_loro_muestra', linea_es(m, '🦜', 'Gustitos') and m['puntitos'] == [], m)
    t, dx, pr, f = await escogido(pg)
    ok(R, 'loro_entra_a_la_fila_despues_del_interrogacion', f['ok'] and [F(x['t']) for x in f['botones']] == [F(x) for x in ['?', '🦜'] + LISTA], f.get('ok') and [x['t'] for x in f['botones']])
    ok(R, 'loro_en_el_centro_y_escogido', centro_ok(f, '🦜'), {'t': t, 'dx': dx, 'pressed': pr})
    o = await pg.evaluate("(t)=>window.__e789.orden(t)", textos)
    ok(R, 'loro_la_hoja_se_vuelve_a_pintar_sin_el_campo_6ac2', o['campo'] is None and o['frase'] is None, o)
    await escribir('')
    bien, a = await estado_arriba(pg, 'violeta', '🦜')
    ok(R, 'vacio_despues_del_loro_no_cambia', bien, a)
    await listo(pg)
    cs = await circulos_split(pg)
    ok(R, 'listo_circulo_split_loro', F((de_g(cs, 'gustos') or {}).get('t')) == F('🦜'), cs)
    await guardar(pg)
    G = await grp_guardado(pg)
    ok(R, 'guardado_loro', any(x['id'] == 'gustos' and x['e'] == '🦜' for x in (G['ls'] or [])), G)
    await tu_plata(pg)
    c = await cajita_plata(pg, 'gustos')
    ok(R, 'tu_plata_loro', linea_es(c, '🦜', 'Gustitos') and c['puntitos'] == [], c)
    await abrir_split(pg); await abrir_color(pg, 'gustos')
    t, dx, pr, f = await escogido(pg)
    ok(R, 'al_abrir_loro_en_la_fila_despues_del_interrogacion', f['ok'] and len(f['botones']) == 22 and F(f['botones'][1]['t']) == F('🦜'), f.get('ok') and [x['t'] for x in f['botones']])
    ok(R, 'al_abrir_loro_en_el_centro', centro_ok(f, '🦜'), {'t': t, 'dx': dx, 'pressed': pr})
    toco = await tocar_boton(pg, '🏠')
    await esperar(pg, 1000)
    t, dx, pr, f = await escogido(pg)
    ok(R, 'tocar_casa_despues_del_loro', toco and centro_ok(f, '🏠'), {'toco': toco, 't': t, 'pressed': pr})
    await listo(pg)
    await abrir_color(pg, 'gustos')
    t, dx, pr, f = await escogido(pg)
    ok(R, 'al_volver_el_loro_ya_no_esta', f['ok'] and [F(x['t']) for x in f['botones']] == [F(x) for x in FILA], f.get('ok') and [x['t'] for x in f['botones']])
    ok(R, 'al_volver_casa_en_el_centro', centro_ok(f, '🏠'), {'t': t, 'dx': dx, 'pressed': pr})
    # 6ac.2: también cuentan las teclas como 1️⃣ y un pictograma con tono de piel
    for v, k in (('1️⃣', 'tecla_1'), ('👍🏽', 'tono_de_piel')):
        await escribir(v)
        bien, a = await estado_arriba(pg, 'violeta', v)
        t, dx, pr, f = await escogido(pg)
        ok(R, f'acepta_{k}_6ac2', bien and centro_ok(f, v) and F(f['botones'][1]['t']) == F(v), [a, t, pr])
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ e05
XSS = '<img src=x onerror="window.__xss=1">'


def archivo(emojis, nombre_='Restaurada'):
    e = est(grp_con(emojis), name=nombre_)
    e.pop('theme', None)
    return e


MALOS = {'casa': XSS, 'comida': 'ab', 'pasajes': '🦜🦜', 'familia': 7, 'gustos': {'x': 1}}


async def sin_html(pg):
    return await pg.evaluate("""()=>({xss:typeof window.__xss!=='undefined',img:!!document.querySelector('#view img[src="x"], #sheet img[src="x"], img[onerror]'),
      texto:/<img|onerror|🦜/.test(document.body.innerText)})""")


async def e05(b):
    R = {}
    # archivo con e malos
    ctx, pg, errs = await abrir(b, est_=est(grp_con()))
    c = await restaurar(pg, archivo(MALOS))
    ok(R, 'malos_pide_confirmar', c)
    s = await pg.evaluate("()=>S.name")
    ok(R, 'malos_el_archivo_entra', s == 'Restaurada', s)
    G = await grp_guardado(pg)
    ok(R, 'malos_grupos_sin_emoji', bool(G['mem']) and all(sin_emoji(x['e']) for x in G['mem']) and all(sin_emoji(x['e']) for x in (G['ls'] or [])), G)
    await tu_plata(pg)
    cs = [await cajita_plata(pg, g) for g in IDS]
    ok(R, 'malos_tu_plata_puntito_y_nombre', all(x is not None and len(x['puntitos']) == 1 and F(x['linea']) == F(NOMBRE['es'][g]) and not x['html_img'] for x, g in zip(cs, IDS)), cs)
    h = await sin_html(pg)
    ok(R, 'malos_sin_html_tu_plata', not any(h.values()), h)
    await abrir_split(pg)
    sp = await circulos_split(pg)
    ok(R, 'malos_split_5_interrogacion', len(sp) == 5 and all(interrogacion_ok(x) for x in sp), sp)
    h = await sin_html(pg)
    ok(R, 'malos_sin_html_split', not any(h.values()), h)
    await cerrar_hojas(pg)
    # archivo con 🦜 (y 🏠)
    c = await restaurar(pg, archivo({'gustos': '🦜', 'casa': '🏠'}, 'Con loro'))
    G = await grp_guardado(pg)
    ok(R, 'loro_entra', await pg.evaluate("()=>S.name") == 'Con loro' and {x['id']: x['e'] for x in (G['mem'] or [])}.get('gustos') == '🦜'
       and {x['id']: x['e'] for x in (G['mem'] or [])}.get('casa') == '🏠', G)
    await tu_plata(pg)
    x = await cajita_plata(pg, 'gustos')
    ok(R, 'loro_tu_plata', linea_es(x, '🦜', 'Gustitos') and x['puntitos'] == [], x)
    await abrir_split(pg)
    sp = await circulos_split(pg)
    ok(R, 'loro_split', F((de_g(sp, 'gustos') or {}).get('t')) == F('🦜') and F((de_g(sp, 'casa') or {}).get('t')) == F('🏠'), sp)
    R['errores'] = errs
    await ctx.close()
    # lo mismo ya guardado en el teléfono (regla 6: el emoji se pinta con esc() o textContent aunque ya se haya revisado)
    ctx, pg, errs = await abrir(b, est_=est(grp_con(MALOS)))
    G = await grp_guardado(pg)
    await tu_plata(pg)
    h = await sin_html(pg)
    ok(R, 'guardado_malo_sin_html_tu_plata', not any(h.values()), h)
    cs = [await cajita_plata(pg, g) for g in IDS]
    ok(R, 'guardado_malo_tu_plata_sin_emoji', all(x is not None and len(x['puntitos']) == 1 and F(x['linea']) == F(NOMBRE['es'][g]) for x, g in zip(cs, IDS)), cs)
    await abrir_split(pg)
    sp = await circulos_split(pg)
    ok(R, 'guardado_malo_split_5_interrogacion', len(sp) == 5 and all(interrogacion_ok(x) for x in sp), sp)
    h = await sin_html(pg)
    ok(R, 'guardado_malo_sin_html_split', not any(h.values()), h)
    R['errores_guardado_malo'] = errs
    await ctx.close()
    # la v7.88 abre un archivo con e (bueno y malo) sin errores
    V788 = v788()
    ok(R, 'v788_disponible', V788 is not None, 'sin la v7.88: poné V788=<carpeta app de proto/v788 @ 1aa53ed6> (ver LEEME.md)')
    if V788:
        ctx, pg, errs = await abrir(b, est_=est(grp_con(sin_clave=True)), carpeta=V788)
        for k, emo in (('loro', {'gustos': '🦜'}), ('malos', MALOS)):
            c = await restaurar(pg, archivo(emo, 'V788 ' + k))
            s = await pg.evaluate("()=>S.name")
            await tu_plata(pg)
            n = await pg.evaluate("()=>document.querySelectorAll('#bgCard [id^=bgC_]').length")
            h = await sin_html(pg)
            ok(R, f'v788_abre_{k}', c and s == 'V788 ' + k and n == 5 and not h['xss'] and not h['img'], {'confirmar': c, 'name': s, 'cajitas': n, 'html': h})
            await cerrar_hojas(pg)
        R['errores_v788'] = errs
        await ctx.close()

    return R


# ================================================================ e06
TODOS = {'casa': '🏠', 'comida': '🍚', 'pasajes': '🚌', 'familia': '💊', 'gustos': '🍦'}


async def e06(b):
    R = {}
    for k in ('ejemplo', 'borrar'):
        g0 = grp_con(TODOS, colores={'casa': 'violeta', 'comida': 'verde', 'pasajes': 'celeste', 'familia': 'rosado', 'gustos': 'dorado'})
        g0[0]['n'] = 'Mi rancho'
        ctx, pg, errs = await abrir(b, est_=est(g0))
        await tu_plata(pg)
        c = await cajita_plata(pg, 'gustos')
        ok(R, f'{k}_antes_se_ve_el_emoji', linea_es(c, '🍦', 'Gustitos'), c)
        c = await cajita_plata(pg, 'casa')
        ok(R, f'{k}_antes_se_ve_el_emoji_con_nombre_propio', linea_es(c, '🏠', 'Mi rancho'), c)
        await mas(pg, 'ayuda' if k == 'ejemplo' else 'datos')
        if k == 'ejemplo':
            await pg.click('#sheet [data-action=demo-load][data-k=base]'); await esperar(pg, 500); await confirmar(pg); await cerrar_recorrido(pg)
            G = await grp_guardado(pg)
            ok(R, 'ejemplo_grupos_sin_emoji', all(sin_emoji(x['e']) for x in (G['mem'] or [])) and all(sin_emoji(x['e']) for x in (G['ls'] or [])), G)
            nc = await pg.evaluate("()=>S.pro&&Array.isArray(S.pro.grp)?S.pro.grp.map(g=>[g.id,g.n,g.c]):null")
            ok(R, 'ejemplo_conserva_nombres_y_colores_6ac2', nc is not None and ['casa', 'Mi rancho', 'violeta'] in nc and ['gustos', '', 'dorado'] in nc, nc)
            ok(R, 'ejemplo_sin_emojis_en_localStorage', await pg.evaluate("(E)=>!E.some(e=>Object.keys(localStorage).some(k=>(localStorage.getItem(k)||'').includes(e)))", list(TODOS.values())))
            await cerrar_hojas(pg)
            await tu_plata(pg)
            puerta = pg.locator('#view [data-action=bg-split], #bgEdit')
            if await puerta.count():
                await puerta.first.scroll_into_view_if_needed(); await puerta.first.click(); await esperar(pg, 600)
            else:
                await pg.evaluate("()=>shBgSplit()"); await esperar(pg, 600)
                R['info_ejemplo_split'] = 'sin puerta en Tu plata: shBgSplit()'
            sp = await circulos_split(pg)
            ok(R, 'ejemplo_split_5_interrogacion', len(sp) == 5 and all(interrogacion_ok(x) for x in sp), sp)
        else:
            await pg.click('#sheet [data-action=reset]'); await esperar(pg, 500); await confirmar(pg)
            ok(R, 'borrar_sin_emojis_en_localStorage', await pg.evaluate("(E)=>!E.some(e=>Object.keys(localStorage).some(k=>(localStorage.getItem(k)||'').includes(e)))", list(TODOS.values())))
            ok(R, 'borrar_sin_emojis_en_S', await pg.evaluate("(E)=>{const s=JSON.stringify(S);return !E.some(e=>s.includes(e))}", list(TODOS.values())))
            await recargar(pg)
            ok(R, 'borrar_recargado_sin_emojis', await pg.evaluate("(E)=>{const s=JSON.stringify(S);return !E.some(e=>s.includes(e))}", list(TODOS.values())))
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


# ================================================================ e07
def botones_lector(snap):
    import re
    out = []
    for l in snap.splitlines():
        m = re.match(r'\s*- button "(.*?)"(.*)$', l)
        if m:
            out.append({'name': m.group(1), 'pressed': '[pressed]' in m.group(2) or 'pressed=true' in m.group(2)})
        elif re.match(r'\s*- button( \[|:|$)', l):
            out.append({'name': '', 'pressed': '[pressed]' in l})
    return out


async def e07(b):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await abrir(b, est_=est(grp_con(), lang=lang), lang=lang)
        await abrir_split(pg); await abrir_color(pg, 'gustos')
        f = await fila(pg)
        if not ok(R, f'{lang}_fila_existe', f['ok']):
            R[f'errores_{lang}'] = errs; await ctx.close(); continue
        snap = await pg.locator('[data-e789=fila]').aria_snapshot()
        bl = botones_lector(snap)
        ok(R, f'{lang}_lector_21_botones', len(bl) == 21, snap[:600])
        ok(R, f'{lang}_lector_interrogacion_se_llama_sin_emoji', bool(bl) and bl[0]['name'] == T(lang, 'bg_emo_no'), bl[:2])
        ok(R, f'{lang}_lector_cada_emoji_su_nombre', [F(x['name']) for x in bl[1:]] == [F(x) for x in LISTA], [x['name'] for x in bl])
        ok(R, f'{lang}_lector_pressed_solo_el_interrogacion', [i for i, x in enumerate(bl) if x['pressed']] == [0] and f['pressed'] == [0], [bl, f['pressed']])
        llego, _ = await ir_a(pg, '🍦')
        snap = await pg.locator('[data-e789=fila]').aria_snapshot()
        bl = botones_lector(snap)
        i = 1 + LISTA.index('🍦')
        f = await fila(pg)
        ok(R, f'{lang}_lector_pressed_solo_el_helado', llego and [k for k, x in enumerate(bl) if x['pressed']] == [i] and f['pressed'] == [i], [f['pressed'], [x for x in bl if x['pressed']]])
        # teclado: desde «Otro emoji», Tab entra a la fila; las flechas mueven el escogido
        otro = pg.locator('#sheet button, #sheet [role=button], #sheet a').filter(has_text=T(lang, 'bg_emo_otro'))
        if await otro.count():
            await otro.first.focus()
            await pg.keyboard.press('Tab'); await esperar(pg, 300)
            dentro = await pg.evaluate("()=>{const f=document.querySelector('[data-e789=fila]'),a=document.activeElement;return !!f&&!!a&&(f===a||f.contains(a))}")
            ok(R, f'{lang}_tab_entra_a_la_fila', dentro)
            await pg.keyboard.press('ArrowRight'); await esperar(pg, 700)
            t, dx, pr, f = await escogido(pg)
            bien, a = await estado_arriba(pg, 'violeta', '🎉')
            ok(R, f'{lang}_flecha_derecha_mueve_el_escogido', centro_ok(f, '🎉') and bien, {'t': t, 'dx': dx, 'pressed': pr, 'arriba': a})
            await pg.keyboard.press('ArrowLeft'); await esperar(pg, 500)
            await pg.keyboard.press('ArrowLeft'); await esperar(pg, 700)
            t, dx, pr, f = await escogido(pg)
            bien, a = await estado_arriba(pg, 'violeta', '🐶')
            ok(R, f'{lang}_flecha_izquierda_mueve_el_escogido', centro_ok(f, '🐶') and bien, {'t': t, 'dx': dx, 'pressed': pr, 'arriba': a})
        else:
            ok(R, f'{lang}_hay_otro_emoji_para_empezar_el_tab', False)
        R[f'errores_{lang}'] = errs
        await ctx.close()
    return R


# ================================================================ e08
async def e08(b):
    R = {}
    primera = True
    for W, H in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                k = f'{W}_{tema}_{lang}'
                ctx, pg, errs = await abrir(b, W=W, H=H, est_=est(grp_con(), lang=lang), tema=tema, lang=lang)
                D = await dicc(pg)
                if primera:
                    primera = False
                    for kk, (es_, en_) in TEXTOS_6AC1.items():
                        ok(R, f'i18n_{kk}', D['es'].get(kk) == es_ and D['en'].get(kk) == en_, [D['es'].get(kk), D['en'].get(kk)])
                    ok(R, 'i18n_paridad', set(D['es']) == set(D['en']), sorted(set(D['es']) ^ set(D['en']))[:20])
                gus = nombre(D, lang, 'gustos')
                await tu_plata(pg)
                be = await pg.evaluate("()=>{const e=document.getElementById('bgEdit');return e?e.innerText.replace(/\\s+/g,' ').trim():null}")
                ok(R, f'{k}_bg_edit_en_pantalla', be is not None and T(lang, 'bg_edit') in be, be)
                await abrir_split(pg)
                x = await fuera(pg, W)
                ok(R, f'{k}_split_nada_se_sale', quieta(x), x)
                ok(R, f'{k}_split_bg_split_b', await pg.evaluate("(t)=>!!window.__e789.menor(t)", T(lang, 'bg_split_b')))
                sp = await circulos_split(pg)
                ok(R, f'{k}_split_interrogacion_blanca_dentro', len(sp) == 5 and all(interrogacion_ok(c) and not c['fuera'] for c in sp), sp)
                await abrir_color(pg, 'gustos')
                h3 = await pg.evaluate("()=>{const h=document.querySelector('#sheetBody h3');return h?h.innerText.replace(/\\s+/g,' ').trim():null}")
                ok(R, f'{k}_titulo', h3 == T(lang, 'bg_color_t', group=gus), [h3, T(lang, 'bg_color_t', group=gus)])
                textos = {'b': T(lang, 'bg_color_b'), 'l': T(lang, 'bg_emo_l'), 'otro': T(lang, 'bg_emo_otro'), 'f': T(lang, 'bg_emo_f')}
                o = await pg.evaluate("(t)=>window.__e789.orden(t)", textos)
                ok(R, f'{k}_frase_y_fila_chica', o['b'] is not None and o['l'] is not None and o['otro_es_boton'], o)
                ok(R, f'{k}_orden_de_arriba_abajo', o['dom'] and all(o[a] is not None and o[c] is not None and o[a]['b'] <= o[c]['t'] + 1
                   for a, c in (('h3', 'b'), ('b', 'cs'), ('cs', 'l'), ('l', 'fila'), ('fila', 'muestra'), ('muestra', 'listo'))), o)
                if o['l'] and o['otro']:
                    ok(R, f'{k}_fila_chica_un_renglon', o['l']['r'] <= o['otro']['l'] + 0.5 and o['l']['t'] < o['otro']['b'] and o['otro']['t'] < o['l']['b'], o)
                x = await fuera(pg, W)
                ok(R, f'{k}_color_nada_se_sale', quieta(x), x)
                llego, _ = await ir_a(pg, '🍦')
                ok(R, f'{k}_llega_a_helado', llego)
                a = await arriba(pg)
                ok(R, f'{k}_emojis_dentro_de_los_circulos', len(a) == 5 and not any(c['fuera'] for c in a) and all(interrogacion_ok(c) for c in a if c['c'] != 'violeta'), a)
                await pg.evaluate("()=>{const f=document.querySelector('[data-e789=fila]');if(f)f.scrollTo({left:f.scrollWidth,behavior:'instant'})}"); await esperar(pg, 700)
                x = await fuera(pg, W)
                ok(R, f'{k}_fila_al_final_la_pagina_no_se_desliza', quieta(x), x)
                llego, _ = await ir_a(pg, '🍦')
                # arrastrar el dedo de lado sobre el título (fuera de la fila): nada se mueve de lado
                tt = await pg.evaluate("()=>{const h=document.querySelector('#sheetBody h3');if(!h)return null;const r=h.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
                if tt:
                    await deslizar(pg, 120, x=tt[0], y=tt[1])
                    x = await fuera(pg, W)
                    ok(R, f'{k}_arrastrar_el_titulo_no_mueve_la_hoja', quieta(x), x)
                if o['otro_es_boton']:
                    await pg.click('[data-e789k=otro]'); await esperar(pg, 600)
                    ok(R, f'{k}_frase_otro_emoji', await pg.evaluate("(t)=>!!window.__e789.menor(t)", T(lang, 'bg_emo_f')))
                    x = await fuera(pg, W)
                    ok(R, f'{k}_otro_emoji_nada_se_sale', quieta(x), x)
                await listo(pg); await guardar(pg)
                await tu_plata(pg)
                c = await cajita_plata(pg, 'gustos')
                ok(R, f'{k}_tu_plata_helado_sin_cortar', linea_es(c, '🍦', gus) and not c['corta'] and c['r']['l'] >= 0 and c['r']['r'] <= W, c)
                await pg.click('#bgC_gustos'); await esperar(pg, 600)
                h = await titulo_hoja(pg)
                x = await fuera(pg, W)
                ok(R, f'{k}_hoja_del_grupo_helado_sin_cortar', linea_es(h, '🍦', gus) and not h['corta'] and quieta(x), [h, x])
                R[f'errores_{k}'] = errs
                await ctx.close()
    return R


# ================================================================ e09
async def e09(b):
    R = {}
    colores = {'casa': 'dorado', 'comida': 'dorado', 'pasajes': 'celeste', 'familia': 'rosado', 'gustos': 'rosado'}
    emo = {'casa': '🏠', 'comida': '🍚', 'familia': '💊'}
    ctx, pg, errs = await abrir(b, est_=est(grp_con(emo, colores=colores)))
    await abrir_split(pg); await abrir_color(pg, 'gustos')
    a = await arriba(pg)
    esperado = {'dorado': '🏠', 'verde': '', 'celeste': '?', 'rosado': '?', 'violeta': ''}
    ok(R, 'gustos_arriba', {x['c']: F(x['t']) for x in a} == {c: F(v) for c, v in esperado.items()}, a)
    f = await fila(pg)
    rosado = rgb(await color_de(pg, 'rosado')); violeta = rgb(await color_de(pg, 'violeta'))
    ok(R, 'gustos_circulo_del_centro_rosado', f['ok'] and f['circulo'] and cerca(rgb(f['circulo']['bg']), rosado, 3), f.get('circulo'))
    llego, _ = await ir_a(pg, '🍦')
    a = await arriba(pg)
    ok(R, 'gustos_helado_en_rosado', llego and F((de(a, 'rosado') or {}).get('t')) == F('🍦') and F((de(a, 'dorado') or {}).get('t')) == F('🏠'), a)
    await pg.click('#sheet .bg-c[data-c=violeta]'); await esperar(pg, 800)
    t, dx, pr, f = await escogido(pg)
    ok(R, 'otro_color_no_pierde_el_emoji', centro_ok(f, '🍦'), {'t': t, 'dx': dx, 'pressed': pr})
    ok(R, 'otro_color_circulo_del_centro_violeta', f.get('ok') and f['circulo'] and cerca(rgb(f['circulo']['bg']), violeta, 3), f.get('circulo'))
    if f.get('circulo'):
        px = await pixeles_centro(pg, violeta)
        ok(R, 'otro_color_pixeles_violeta', px['anillo'] >= 5, px)
    a = await arriba(pg)
    ok(R, 'otro_color_violeta_helado_rosado_familia', F((de(a, 'violeta') or {}).get('t')) == F('🍦') and F((de(a, 'rosado') or {}).get('t')) == F('💊'), a)
    m = await muestra(pg)
    ok(R, 'otro_color_muestra_helado', linea_es(m, '🍦', 'Gustitos'), m)
    await cerrar_hojas(pg)
    for g, c, v in (('familia', 'rosado', '💊'), ('comida', 'dorado', '🍚'), ('casa', 'dorado', '🏠')):
        await abrir_split(pg); await abrir_color(pg, g)
        a = await arriba(pg)
        ok(R, f'{g}_su_circulo_{c}_dice_el_suyo', F((de(a, c) or {}).get('t')) == F(v), a)
        await cerrar_hojas(pg)
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ e10
async def e10(b):
    R = {}
    for mov in ('reduce', 'no-preference'):
        ctx, pg, errs = await abrir(b, est_=est(grp_con()), movimiento=mov)
        await abrir_split(pg); await abrir_color(pg, 'gustos')
        f = await fila(pg)
        if not ok(R, f'{mov}_fila_existe', f['ok']):
            R[f'errores_{mov}'] = errs; await ctx.close(); continue
        await pg.evaluate("()=>window.__e789.cronometro()")
        toco = await tocar_boton(pg, '🍚')   # el segundo a la derecha del «?»: entero en la pantalla desde 320 px
        await esperar(pg, 1200)
        cr = await pg.evaluate("()=>window.__e789t||null")
        ms = round(cr['t1'] - cr['t0'], 1) if cr and cr.get('t1') is not None else None
        R[f'info_{mov}_ms_hasta_el_centro'] = {'ms': ms, 'cuadros': cr and cr.get('cuadros')}
        t, dx, pr, f2 = await escogido(pg)
        ok(R, f'{mov}_tocar_lo_escoge', toco and centro_ok(f2, '🍚'), {'toco': toco, 't': t, 'dx': dx, 'pressed': pr})
        if mov == 'reduce':
            ok(R, 'reduce_salta_directo_menos_de_80_ms', toco and ms is not None and ms < 80, {'toco': toco, 'cronometro': cr})
        i = f2['centro']
        cen, vec = f2['botones'][i], f2['botones'][i + 1]
        r = max(cen['txt_h'] / max(vec['txt_h'], 0.1), cen['txt_w'] / max(vec['txt_w'], 0.1))
        rmin = min(cen['txt_h'] / max(vec['txt_h'], 0.1), cen['txt_w'] / max(vec['txt_w'], 0.1))
        if mov == 'reduce':
            ok(R, 'reduce_el_del_centro_no_cambia_de_tamano', 0.97 <= rmin and r <= 1.03, [cen, vec])
        else:
            ok(R, 'sin_reducir_el_del_centro_mas_grande', r >= 1.04, [cen, vec])
        R[f'errores_{mov}'] = errs
        await ctx.close()
    return R


# ================================================================ e11
async def e11(b):
    """6ac.2: «Con un emoji válido en «Otro emoji», la hoja se vuelve a pintar con él en la fila: el campo se cierra y el teclado se va.» También
    cuando el emoji escrito ya está en la fila (🏠): campo cerrado, nada editable con el foco, «Otro emoji» sin aria-expanded="true", 🏠 en el
    centro y escogido, la fila sin un lugar de más (los 21 de siempre). A 320 y 390, ES y EN."""
    R = {}
    for W, H in ((320, 568), (390, 844)):
        for lang in ('es', 'en'):
            k = f'{W}_{lang}'
            ctx, pg, errs = await abrir(b, W=W, H=H, est_=est(grp_con(), lang=lang), lang=lang)
            await abrir_split(pg); await abrir_color(pg, 'gustos')
            llego, _ = await ir_a(pg, '🍦')
            ok(R, f'{k}_llega_a_helado', llego)
            textos = {'b': T(lang, 'bg_color_b'), 'l': T(lang, 'bg_emo_l'), 'otro': T(lang, 'bg_emo_otro'), 'f': T(lang, 'bg_emo_f')}
            o = await pg.evaluate("(t)=>window.__e789.orden(t)", textos)
            if not ok(R, f'{k}_otro_emoji_es_boton', o['otro_es_boton'], o):
                R[f'errores_{k}'] = errs; await ctx.close(); continue
            await pg.click('[data-e789k=otro]'); await esperar(pg, 600)
            o = await pg.evaluate("(t)=>window.__e789.orden(t)", textos)
            ok(R, f'{k}_control_el_campo_se_abre', o['campo'] is not None, o)
            if o['campo'] is None:
                R[f'errores_{k}'] = errs; await ctx.close(); continue
            R[f'info_{k}_aria_expanded_abierto'] = await pg.evaluate("()=>{const e=document.querySelector('[data-e789k=otro]');return e?e.getAttribute('aria-expanded'):null}")
            await pg.locator('[data-e789k=campo]').fill('🏠')
            await pg.evaluate("()=>{const e=document.querySelector('[data-e789k=campo]');if(e)e.dispatchEvent(new Event('change',{bubbles:true}))}")
            await esperar(pg, 700)
            o = await pg.evaluate("(t)=>window.__e789.orden(t)", textos)
            ok(R, f'{k}_casa_escrita_el_campo_se_cierra', o['campo'] is None and o['n_campos'] == 0 and o['frase'] is None, o)
            foco = await pg.evaluate("""()=>{const a=document.activeElement;return a?{tag:a.tagName,editable:a.matches('input,textarea,select,[contenteditable=true]')}:null}""")
            ok(R, f'{k}_casa_escrita_sin_foco_en_un_campo', foco is None or not foco['editable'], foco)
            ae = await pg.evaluate("(t)=>{const N=s=>String(s||'').replace(/\\s+/g,' ').trim();const b=[...document.querySelectorAll('#sheet button,#sheet [role=button],#sheet a')].find(e=>N(e.textContent)===t);return b?{hay:true,v:b.getAttribute('aria-expanded')}:{hay:false}}", textos['otro'])
            ok(R, f'{k}_casa_escrita_otro_emoji_sin_aria_expanded_true', ae['hay'] and ae.get('v') != 'true', ae)
            R[f'info_{k}_aria_expanded_cerrado'] = ae.get('v')
            t, dx, pr, f = await escogido(pg)
            ok(R, f'{k}_casa_escrita_en_el_centro_y_escogida', centro_ok(f, '🏠'), {'t': t, 'dx': dx, 'pressed': pr})
            ok(R, f'{k}_casa_escrita_la_fila_sin_lugar_de_mas', f['ok'] and [F(x['t']) for x in f['botones']] == [F(x) for x in FILA], f.get('ok') and [x['t'] for x in f['botones']])
            bien, a = await estado_arriba(pg, 'violeta', '🏠')
            ok(R, f'{k}_casa_escrita_arriba', bien, a)
            m = await muestra(pg)
            ok(R, f'{k}_casa_escrita_muestra', linea_es(m, '🏠', nombre(await dicc(pg), lang, 'gustos')) and m['puntitos'] == [], m)
            R[f'errores_{k}'] = errs
            await ctx.close()
    return R


CASOS = [('e01-sin-emoji', e01), ('e02-deslizar', e02), ('e03-guardar', e03), ('e04-otro', e04), ('e05-archivo', e05),
         ('e06-ejemplo-borrar', e06), ('e07-lector', e07), ('e08-anchos', e08), ('e09-colores', e09), ('e10-movimiento', e10),
         ('e11-otro-de-la-fila', e11)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'v789/emoji.py'))
