"""q05 · 6m.1 i (8f 4; W11 «b»): con ₡0 de ahorro, la tarjeta del ahorro dice la frase.

v7.114 · spec 6bq.5b 2 (M2, Wilmer 11 nov 04:47:55Z): la cajita «Ahorro de emergencia» se quitó de Hoy («Las cifras quitadas siguen en Progreso»).
Antes (6m.1 f 3) este caso pedía que la cajita dijera solo ₡0 y que tocarla llevara a Progreso (v7.83.1, spec 6z.7). Ya no hay cajita que leer ni
tocar: se pide que NO esté en Hoy, y la frase se sigue leyendo donde quedó la cifra, en la tarjeta del ahorro de Progreso (#fundProg), a la que se
llega por la pestaña.

Qué mide (390 y 320 en español, 375 en inglés; a 390 también de noche), con ahorro en ₡0, sin entradas ni salidas y con lo básico:
  - en Hoy no hay cajita de eb_fund (control: las dos que quedan, eb_hours y eb_until, sí están);
  - en Progreso, la tarjeta #fundProg dice sav_hero_zero y no fl_empty;
  - con ₡20,000 de ahorro (una entrada), la misma tarjeta ya no dice sav_hero_zero (control de que la frase depende del ₡0).
Con la v7.113 falla: la cajita del ahorro está en Hoy.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, abierta, cajitas_hoy, solo_este, t  # noqa: E402


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light')):
        for var, fund in (('cero', {'balance': 0, 'monthly': 20000, 'log': []}),
                          ('con_ahorro', {'balance': 20000, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 20000}]})):
            k = f'{W}_{lang}_{tema}_{var}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema, fund=fund))
            await a_pestana(pg, 'today')
            cj = await cajitas_hoy(pg)
            R[f'info_{k}_cajitas'] = {x: bool(v) for x, v in cj.items()}
            R[f'ok_control_{k}_siguen_las_dos_cajitas'] = bool(cj.get('eb_hours')) and bool(cj.get('eb_until'))
            R[f'ok_{k}_sin_cajita_del_ahorro_en_hoy'] = cj.get('eb_fund') is None   # v7.114 · spec 6bq.5b 2
            await a_pestana(pg, 'progress')
            fp = await pg.evaluate("()=>{const e=document.getElementById('fundProg');if(!e)return null;return {txt:e.innerText}}")
            txt = (fp or {}).get('txt', '')
            R[f'info_{k}_tarjeta'] = txt[:200]
            R[f'ok_control_{k}_la_tarjeta_del_ahorro_esta_en_progreso'] = bool(fp) and not await abierta(pg)
            frase, vacia = await t(pg, 'sav_hero_zero'), await t(pg, 'fl_empty')
            if var == 'cero':
                R[f'ok_{k}_la_tarjeta_dice_la_frase'] = frase in txt
                R[f'ok_{k}_la_tarjeta_no_dice_fl_empty'] = vacia not in txt
            else:
                R[f'ok_control_{k}_sin_la_frase_con_ahorro'] = bool(fp) and frase not in txt
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q05', caso)
