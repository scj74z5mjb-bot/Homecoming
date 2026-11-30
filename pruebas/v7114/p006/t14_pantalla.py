"""t14 · 6bo.13 punto 14 · PANTALLA: a 320, 360, 390 y 440, día y noche, ES y EN, las dos letras: nada fuera de pantalla; nombres con HTML no se ejecutan; paridad del diccionario (6bo.9).

Estado: día de pago 1, hoy 1 nov: tres filas de noviembre (Préstamo, Visa, Carro) y una cuarta con un nombre largo que parte en dos renglones. Todo se mide en el DOM ya dibujado.
  tarjeta_en_pantalla (por ancho × tema × idioma = 16 páginas) ·
    · la tarjeta, sus filas y sus botones caben en el ancho (nada a la izquierda de 0 ni a la derecha del ancho); la página no se ensancha; la tarjeta no desborda por dentro;
    · una columna de cajitas, una por fila: todas con el mismo ancho y el mismo borde izquierdo (ninguna cajita sola en una fila de dos);
    · a 360 y más, los montos quedan en la MISMA columna (mismo borde derecho) aunque un nombre parta en dos renglones; por debajo de 360 (320) cada cajita va como las de siempre: nombre, monto y fecha
      una debajo de la otra y los montos alineados a la IZQUIERDA (mismo borde izquierdo, cada monto debajo del nombre);
    · el nombre y la fecha a la izquierda del monto (a 360 y más); botones con al menos 40 px de alto y dentro de la tarjeta.
  html · un nombre de deuda con HTML (`<img src=x onerror=…>`, `<b>`) sale como texto, no se ejecuta (`esc()`, regla 6) en la tarjeta y en la hoja de «Sí»; ninguna etiqueta nueva dentro de la fila.
  diccionario · cada clave nueva (CONTRATO) existe en ES y EN, con los mismos {marcadores}, sin vacío; el EN no es igual al ES (salvo palabras iguales como «OK»); los textos ES que el spec ya fija son los del spec;
    y el diccionario entero sigue en paridad 1:1 (regla 7). `ctrl_paridad_general` (CONTROL, pasa también sin P006): las claves del ES y del EN son las mismas.
  `FONTCONFIG_FILE=$PWD/letra-angosta.conf` corre lo mismo con la otra letra (pruebas/letra-angosta.conf). El inglés usa el idioma de la página (S.lang).
Mutantes: los montos con `justify-content:space-between` y el nombre ancho (cada monto en una columna distinta cuando un nombre parte en dos); sin el cambio de columna por debajo de 360; sin `esc()` (el HTML se ejecuta);
una cajita `width:50%` (dos por fila); `white-space:nowrap` en el nombre (desborda a 320).
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403

ANCHOS = [(320, 568), (360, 740), (390, 844), (440, 956)]
NOMBRE_LARGO = 'Préstamo personal del banco para el carro de la familia'


def estado(lang='es', tema='light', nombre_html=None):
    d = [deuda('p', 'Préstamo', 'loan', 1200000, 60000, 10, apr=20), deuda('v', 'Visa', 'card', 300000, 25000, 20, apr=36),
         deuda('c', 'Carro', 'loan', 4000000, 90000, 25, apr=12), deuda('l', nombre_html or NOMBRE_LARGO, 'loan', 900000, 45000, 28, apr=15)]
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25'), pago_mes('o4', 'l', '2026-10-28')]
    e = est(d, pagos, payday=1)
    e['lang'] = lang; e['theme'] = tema
    return e


GEOM = "()=>{" + JS_N + JS_VIS + r"""
 const c=[...document.querySelectorAll('#view .card.nudge')].filter(vis).find(x=>x.querySelector('[data-yp-row]'));
 if(!c)return null;
 const W=innerWidth,R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}};
 const rows=[...c.querySelectorAll('[data-yp-row]')].map(r=>({row:R(r),name:R(r.querySelector('[data-yp-n]')),amt:R(r.querySelector('[data-yp-a]')),date:R(r.querySelector('[data-yp-d]')),
   nameH:r.querySelector('[data-yp-n]').getBoundingClientRect().height}));
 const bs=[...c.querySelectorAll('button')].filter(vis).map(R);
 return {W,card:R(c),rows,bs,pagina:document.documentElement.scrollWidth,cuerpo:document.body.scrollWidth,desborda:c.scrollWidth>c.clientWidth+1,
   fuera:[R(c),...rows.map(x=>x.row),...bs].some(x=>x.l<-0.5||x.r>W+0.5)}}"""


def revisar(g, W):
    """Lo que 6bo.9 dice, sobre lo medido. Devuelve {nombre: bool}."""
    ok = {}
    ok['dentro_de_la_pantalla'] = not g['fuera']
    ok['pagina_no_se_ensancha'] = g['pagina'] <= W + 0.5 and g['cuerpo'] <= W + 0.5
    ok['tarjeta_no_desborda'] = not g['desborda']
    R = g['rows']
    ok['una_columna_mismo_ancho_y_borde'] = len({round(r['row']['w']) for r in R}) == 1 and len({round(r['row']['l']) for r in R}) == 1 and len(R) >= 4
    ok['cajitas_una_debajo_de_otra'] = all(R[i]['row']['b'] <= R[i + 1]['row']['t'] + 0.5 for i in range(len(R) - 1))
    if W >= 360:
        ok['montos_misma_columna_derecha'] = max(r['amt']['r'] for r in R) - min(r['amt']['r'] for r in R) <= 1.0
        ok['nombre_y_fecha_a_la_izquierda_del_monto'] = all(r['name']['r'] <= r['amt']['l'] + 1 and r['date']['r'] <= r['amt']['l'] + 1 for r in R)
        ok['hay_un_nombre_de_dos_renglones'] = any(r['nameH'] > 1.6 * min(x['nameH'] for x in R) for r in R)
    else:
        ok['montos_alineados_a_la_izquierda'] = max(r['amt']['l'] for r in R) - min(r['amt']['l'] for r in R) <= 1.0
        ok['nombre_monto_fecha_en_columna'] = all(r['name']['b'] <= r['amt']['t'] + 1 and r['amt']['b'] <= r['date']['t'] + 1 for r in R)
    ok['botones_dentro_de_la_tarjeta'] = all(b['l'] >= g['card']['l'] - 0.5 and b['r'] <= g['card']['r'] + 0.5 for b in g['bs']) and len(g['bs']) >= 2
    ok['botones_de_40px_o_mas'] = all(b['h'] >= 40 for b in g['bs'])
    return ok


async def tarjeta_en_pantalla(nueva):
    R = {}
    malos = []
    sin_tarjeta = []
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W, H in ANCHOS:
                ctx, pg, errs = await abrir(nueva, estado(lang, tema), '2026-11-01', W=W, H=H, tema=tema)
                t = await tarjeta_espera(pg, 1500)
                if t is None:
                    sin_tarjeta.append((lang, tema, W))
                    await ctx.close(); continue
                g = await pg.evaluate(GEOM)
                if g is None:
                    sin_tarjeta.append((lang, tema, W, 'sin filas con data-yp-row'))
                else:
                    for k, v in revisar(g, W).items():
                        if not v:
                            malos.append((lang, tema, W, k))
                if sin_errores(errs):
                    malos.append((lang, tema, W, 'consola', sin_errores(errs)[:2]))
                await ctx.close()
    R['ok_la_tarjeta_sale_en_las_16_combinaciones'] = not sin_tarjeta
    R['ok_la_geometria_de_6bo9'] = not malos and not sin_tarjeta
    if sin_tarjeta:
        R['dif_sin_tarjeta'] = sin_tarjeta[:6]
    if malos:
        R['dif_malos'] = malos[:12]
    return R


async def html(nueva):
    raro = '<img src=x onerror="window.__xss=1"><b>x</b>'
    e = estado('es', 'light', nombre_html=raro)
    ctx, pg, errs = await abrir(nueva, e, '2026-11-01', init=["window.addEventListener('error',()=>{});"])
    R = {}
    t = await tarjeta_espera(pg, 1500)
    R['ok_la_tarjeta_sale'] = t is not None
    if t:
        fila = [r for r in t['rows'] if r['id'] == 'l']
        R['ok_el_nombre_sale_como_texto'] = bool(fila) and '<img' in (fila[0]['name'] or '').lower() and '<b>' in (fila[0]['name'] or '').lower()
        n_img = await pg.evaluate("()=>document.querySelectorAll('#view .card.nudge [data-yp-row] img, #view .card.nudge [data-yp-row] b').length")
        R['ok_ninguna_etiqueta_dentro_de_la_fila'] = n_img == 0
        h = await tocar_si(pg)
        R['ok_la_hoja_abre'] = bool(h)
        if h:
            n2 = await pg.evaluate("()=>document.querySelectorAll('#sheet .mp-row img, #sheet .mp-row b').length")
            R['ok_hoja_sin_etiquetas_dentro_de_la_fila'] = n2 == 0
            R['ok_hoja_el_nombre_es_texto'] = any('<img' in (r['name'] or '') for r in h['rows'])
    R['ok_no_se_ejecuto'] = await pg.evaluate("()=>window.__xss!==1")
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CLAVES = ['yp_yes', 'yp_later', 'yp_still', 'yp_toast', 'yp_sheet', 'pd30_q']      # + yp_t o yp_tU (al menos una); ver CONTRATO.md


async def diccionario(nueva):
    ctx, pg, errs = await abrir(nueva, estado(), '2026-11-01')
    d = await pg.evaluate("()=>({es:I18N.es,en:I18N.en})")
    R = {}
    es, en = d['es'], d['en']
    claves = CLAVES + [k for k in ('yp_t', 'yp_tU') if k in es or k in en]
    R['ok_hay_titulo'] = ('yp_t' in es) or ('yp_tU' in es)
    marc = lambda s: sorted(re.findall(r'\{[a-zA-Z0-9_]+\}', s or ''))
    malos = []
    for k in claves:
        a, b = es.get(k), en.get(k)
        if not a or not b:
            malos.append((k, 'falta'))
        elif marc(a) != marc(b):
            malos.append((k, 'marcadores distintos', marc(a), marc(b)))
        elif a == b and k not in ('yp_toast',):
            malos.append((k, 'el EN es igual al ES'))
    R['ok_claves_nuevas_en_es_y_en'] = not malos
    if malos:
        R['dif_claves'] = malos
    R['ok_textos_es_del_spec'] = es.get('yp_yes') == 'Sí' and es.get('yp_later') == 'Recordame' and es.get('yp_still') == 'Todavía no' and es.get('pd30_q') == '¿Te pagan el 30?'
    q, u = es.get('yp_t'), es.get('yp_tU')
    R['ok_titulo_es_Q_o_U'] = q == '¿Ya pagaste?' or u == '¿Ya pagaste lo que vence hasta el {date}?'
    R['ok_hoja_es'] = (es.get('yp_sheet') or '').replace(' ', ' ') == 'Pagos hasta el {date}'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def ctrl_paridad_general(nueva):
    """CONTROL: el diccionario entero sigue en paridad 1:1 (regla 7), con la v7.114 de hoy y con la nueva."""
    ctx, pg, errs = await abrir(nueva, estado(), '2026-11-01')
    d = await pg.evaluate("()=>({es:Object.keys(I18N.es),en:Object.keys(I18N.en)})")
    solo_es = sorted(set(d['es']) - set(d['en'])); solo_en = sorted(set(d['en']) - set(d['es']))
    R = {'ok_ctrl_misma_lista_de_claves': not solo_es and not solo_en, 'info_solo_es': solo_es[:10], 'info_solo_en': solo_en[:10], 'errores': sin_errores(errs)}
    await ctx.close()
    return R


CASOS = [('tarjeta_en_pantalla', tarjeta_en_pantalla), ('html', html), ('diccionario', diccionario), ('ctrl_paridad_general', ctrl_paridad_general)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't14_pantalla'))
