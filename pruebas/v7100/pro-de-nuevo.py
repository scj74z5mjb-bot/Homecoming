"""v7100/pro-de-nuevo.py · spec 6az.4: «Se puede ver otra vez con “Ver el recorrido otra vez”: allí sale después del de Tu plata si el PRO
está activo con grupos.»

PRO prendido sin grupos (est_base) › primera vez «Guardar» en «Cuánto va a cada grupo» › el recorrido del PRO hasta «Listo». Después:
Ajustes › «Más» › «Ver el recorrido otra vez» › el de Hoy hasta «Listo» › abrir Tu plata: sale el de Tu plata (sus consejos se ven otra vez) y,
después de él, el del PRO. Se acepta que sea un recorrido aparte que sale al terminar el de Tu plata o los mismos pasos seguidos.
  · ok_*_primera_vez        el recorrido del PRO salió al guardar la primera vez (si no, lo demás no prueba nada)
  · ok_*_hoy                «Ver el recorrido otra vez» abre el de Hoy
  · ok_*_tu_plata_primero   en Tu plata, lo primero es el recorrido de Tu plata (ct_mn1_t, texto que 6az no cambia, leído de I18N)
  · ok_*_pro_despues        lo que sale después de los pasos de Tu plata son pro_t1_t … pro_t3_t, en ese orden (sin HC_PEGAR: 3 pasos)
A 390 × 844 en español y 440 × 956 en inglés, de día. Uso: python v7100/pro-de-nuevo.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import (abrir, est_base, ir, sale, recorrer, resumen, norm, guardar_grupos, TX, ok, correr_uno, esperar)  # noqa: E402

COMBOS = [(390, 844, 'light', 'es'), (440, 956, 'light', 'en')]


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in COMBOS:
        k = f'{W}_{tema}_{lang}'
        if os.environ.get('V7100_COMBOS') and k not in os.environ['V7100_COMBOS']:
            continue
        ctx, pg, errs = await abrir(b, W, H, est_base(), tema, lang)
        try:
            await ir(pg, 'savings')
            await guardar_grupos(pg)
            p0 = await sale(pg)
            primera = await recorrer(pg, p0) if p0 else []
            ok(R, f'{k}_primera_vez', len(primera) == 3 and norm(primera[0]['t']) == norm(TX[lang]['pro_t1_t']), [p['t'] for p in primera])
            # Ajustes › «Más» › «Ver el recorrido otra vez» (como v762test.mas)
            await pg.click('header [data-action=settings]'); await esperar(pg, 700)
            await pg.evaluate("(()=>{if(document.querySelector('#view .aj-grupo')){document.querySelectorAll('#view .aj-cab[aria-expanded=false]').forEach(b=>b.click());return}document.querySelector('#view [data-action=more],#sheet [data-action=more]').click()})()"); await esperar(pg, 600)
            await pg.click('#sheet [data-action=tour]:not([data-tt]), #view [data-action=tour]:not([data-tt])')
            h0 = await sale(pg)
            hoy = await recorrer(pg, h0) if h0 else []
            ok(R, f'{k}_hoy', len(hoy) >= 1 and await pg.evaluate("()=>tab") == 'today', [p['t'] for p in hoy])
            await ir(pg, 'savings')
            titulos = []
            for _ in range(2):       # el de Tu plata y, si es aparte, el del PRO
                x = await sale(pg)
                if not x:
                    break
                titulos += [norm(p['t']) for p in await recorrer(pg, x)]
            mn1 = norm(await pg.evaluate("(l)=>I18N[l].ct_mn1_t", lang))
            R[f'info_{k}_titulos'] = titulos
            ok(R, f'{k}_tu_plata_primero', bool(titulos) and titulos[0] == mn1, {'titulos': titulos, 'ct_mn1_t': mn1})
            pro = [norm(TX[lang][f'pro_t{i}_t']) for i in range(1, 4)]
            ok(R, f'{k}_pro_despues', len(titulos) >= 4 and titulos[-3:] == pro and pro[0] not in titulos[:-3], {'titulos': titulos, 'esperados_al_final': pro})
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('pro-de-nuevo', caso)
