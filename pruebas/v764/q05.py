"""q05 · 6m.1 f 3 y 6m.1 i (8f 4; W11 «b»): con ₡0 de ahorro la cajita dice ₡0 y la hoja dice la frase.

Qué mide (390 y 320 en español, 375 en inglés; a 390 también de noche), con ahorro en ₡0, sin entradas ni salidas y con lo básico:
  - la cajita de eb_fund dice solo ₡0: fuera del rótulo, «›» y el monto no trae otro texto (ni sav_months, ni sav_hero_zero, ni fl_empty);
  - tocarla lleva a Progreso (v7.83.1, spec 6z.7; antes abría «Entradas y salidas»), y la tarjeta #fundProg dice sav_hero_zero y no fl_empty.
  - Con ₡20,000 de ahorro (una entrada), la misma tarjeta ya no dice sav_hero_zero (control de que la frase depende del ₡0).
Con la v7.63 falla: no hay cajita del ahorro en Hoy (la hoja sí existe, con fl_empty cuando no hay nada).

Supuestos: «dice solo ₡0» = el texto de la cajita sin el rótulo y sin «›» es «₡0» (con el símbolo de la moneda del estado).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, abierta, cajitas_hoy, cerrar_hoja, solo_este, t, texto_hoja, titulo_hoja, tocar_cajita  # noqa: E402


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light')):
        for var, fund in (('cero', {'balance': 0, 'monthly': 20000, 'log': []}),
                          ('con_ahorro', {'balance': 20000, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 20000}]})):
            k = f'{W}_{lang}_{tema}_{var}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema, fund=fund))
            await a_pestana(pg, 'today')
            c = (await cajitas_hoy(pg)).get('eb_fund')
            R[f'info_{k}_cajita'] = c and c['texto']
            R[f'ok_{k}_esta_la_cajita'] = bool(c and c['es_boton'])
            if var == 'cero':
                resto = (c or {}).get('texto_sin_rotulo', '').replace('›', '').strip()
                R[f'ok_{k}_dice_solo_cero'] = resto == '₡0'
            if await tocar_cajita(pg, 'eb_fund'):   # v7.83.1 · spec 6z.7: lleva a Progreso; la frase la dice la tarjeta #fundProg
                await pg.wait_for_timeout(900)
                fp = await pg.evaluate("()=>{const e=document.getElementById('fundProg');if(!e)return null;const r=e.getBoundingClientRect();return {txt:e.innerText,top:r.top,h:innerHeight}}")
                tab = await pg.evaluate("()=>{const b=document.querySelector('.tabs [aria-current=page],.tabs .tab.on');return b?b.dataset.tab:null}")
                txt = (fp or {}).get('txt', '')
                R[f'info_{k}_tarjeta'] = txt[:200]
                R[f'ok_{k}_lleva_a_progreso'] = tab == 'progress' and not await abierta(pg) and bool(fp) and 0 <= fp['top'] < fp['h']
                frase, vacia = await t(pg, 'sav_hero_zero'), await t(pg, 'fl_empty')
                if var == 'cero':
                    R[f'ok_{k}_la_tarjeta_dice_la_frase'] = frase in txt
                    R[f'ok_{k}_la_tarjeta_no_dice_fl_empty'] = vacia not in txt
                else:
                    R[f'ok_control_{k}_sin_la_frase_con_ahorro'] = frase not in txt
            await cerrar_hoja(pg)
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q05', caso)
