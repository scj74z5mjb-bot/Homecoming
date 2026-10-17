"""p09 · P9 (W7 «a»; spec propuesto 6m.13): las monedas de Ajustes miden 44 px de ancho o más.

Qué mide: a 390, 360 y 320 px, en español y en inglés, cada botón de moneda (data-action=currency) de Ajustes: ancho ≥ 44 px y alto ≥ 44 px,
entero dentro de la pantalla, sin cortar su texto, y la página no se sale a lo ancho. Tocar «$» sigue eligiendo «$» (aria-pressed).
Control: hay cinco monedas (₡, $, €, £ y MX$, como en la v7.62) y el toque cambia S.cur.

Supuestos (el plan no los fija):
  - Las monedas se buscan por data-action=currency. Están en Ajustes o, como en la v7.62, en la hoja «Más» de Ajustes (data-action=more):
    se busca primero en Ajustes y, si no están a la vista, se abre «Más». (P24, en la v7.64, puede moverlas: el caso las sigue buscando así.)
  - «Monedas» = los cinco botones. El de «MX$» ya mide más de 44; los otros cuatro son los que tienen que crecer.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import EST, abrir_ajustes, esperar, solo_este, tocar  # noqa: E402

MONEDAS_JS = """()=>{const W=innerWidth;return {desborde:document.documentElement.scrollWidth>W+0.5,m:[...document.querySelectorAll('[data-action=currency]')].filter(b=>{const r=b.getBoundingClientRect();
  return r.width>0&&r.height>0&&getComputedStyle(b).visibility!=='hidden'}).map(b=>{const r=b.getBoundingClientRect();return {c:b.dataset.c||b.textContent.trim(),
  ancho:Math.round(r.width*10)/10,alto:Math.round(r.height*10)/10,dentro:r.left>=-0.5&&r.right<=W+0.5,cortado:b.scrollWidth>b.clientWidth+1,
  elegida:b.getAttribute('aria-pressed')==='true'}})}}"""


async def caso(nueva):
    R = {}
    for W in (390, 360, 320):
        for lang in ('es', 'en'):
            k = f'{W}_{lang}'
            ctx, pg, errs = await nueva(W=W, H=844, est=EST(lang=lang), locale='es-CR' if lang == 'es' else 'en-US')
            await abrir_ajustes(pg)
            d = await pg.evaluate(MONEDAS_JS)
            if not d['m']:
                R[f'info_{k}_abre_mas'] = await tocar(pg, '#view [data-action=more]')
                d = await pg.evaluate(MONEDAS_JS)
            m = d['m']
            R[f'info_{k}_monedas'] = [[x['c'], x['ancho'], x['alto']] for x in m]
            R[f'ok_control_{k}_cinco_monedas'] = len(m) == 5
            R[f'ok_{k}_44_de_ancho'] = bool(m) and all(x['ancho'] >= 44 for x in m)
            R[f'ok_{k}_44_de_alto'] = bool(m) and all(x['alto'] >= 44 for x in m)
            R[f'ok_{k}_dentro_y_sin_cortar'] = bool(m) and all(x['dentro'] and not x['cortado'] for x in m) and not d['desborde']
            if W == 390:
                await pg.click('[data-action=currency][data-c="$"]'); await esperar(pg, 500)
                d2 = await pg.evaluate(MONEDAS_JS)
                if not d2['m'] and await tocar(pg, '#view [data-action=more]'):
                    d2 = await pg.evaluate(MONEDAS_JS)
                R[f'ok_control_{k}_tocar_cambia_la_moneda'] = await pg.evaluate("()=>S.cur") == '$'
                R[f'ok_{k}_la_elegida_queda_marcada'] = [x['c'] for x in d2['m'] if x['elegida']] == ['$']
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p09', caso)
