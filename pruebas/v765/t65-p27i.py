"""t65-p27i · spec 6n.5 i (W3 «a», 10 oct): la hoja «Agregué» (shFund('add')) lleva debajo del título «Cualquier monto cuenta.»
(clave nueva sh_fund_add_sub; EN «Any amount counts.», para ver).

Lo demás de 6n.5 («faltan {amount} · {month}» debajo del monto de «Siguiente paso») lo mide t65-p27 (entra en la v7.65.1). La bajada de «Usé»
(«Para eso está.», anexo A) la mide t65-p25.

Qué mide, en español y en inglés: Tu plata › «Agregué» abre su hoja; el primer párrafo después del título dice el texto nuevo; la clave está en el
diccionario en los dos idiomas. Y la hoja «Usé» sigue con su bajada (sh_fund_use_sub), no con la nueva.
Control: la hoja abre con el campo del monto (fAmt).
Con la v7.64 falla: «Agregué» no tiene bajada.
Mutante que tiene que agarrar: la bajada nueva también en «Usé».
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, diccionario, esperar, t, cerrar_hoja  # noqa: E402

SUB = {'es': 'Cualquier monto cuenta.', 'en': 'Any amount counts.'}
BAJADA_JS = "()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const h=s.querySelector('h3');let x=h&&h.nextElementSibling;return {titulo:h?h.textContent:null,bajada:x&&x.tagName==='P'?x.textContent.replace(/[\\u00a0\\u202f]/g,' ').trim():null,campo:!!document.getElementById('fAmt')}}"


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, est=EST(lang=lang))
        d = await diccionario(pg)
        R[f'ok_{lang}_clave_en_el_diccionario'] = bool(d) and d[lang].get('sh_fund_add_sub') == SUB[lang]
        await a_pestana(pg, 'progress')   # v7.83 · spec 6z.1: «Agregué» y «Usé» están en la tarjeta del ahorro de Progreso
        await pg.click('#view [data-action=fund][data-k=add]'); await esperar(pg, 650)
        a = await pg.evaluate(BAJADA_JS)
        R[f'info_{lang}_agregue'] = a
        R[f'ok_control_{lang}_agregue_abre'] = bool(a) and a['campo'] and a['titulo'] == await t(pg, 'sh_fund_add')
        R[f'ok_{lang}_agregue_con_bajada'] = bool(a) and a['bajada'] == SUB[lang]
        await cerrar_hoja(pg)
        await pg.click('#view [data-action=fund][data-k=use]'); await esperar(pg, 650)
        u = await pg.evaluate(BAJADA_JS)
        R[f'info_{lang}_use'] = u
        R[f'ok_{lang}_use_sin_la_bajada_nueva'] = bool(u) and u['bajada'] == await t(pg, 'sh_fund_use_sub')
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p27i', caso)
