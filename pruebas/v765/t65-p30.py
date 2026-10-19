"""t65-p30 · spec 6n.3 (P30; O6 «c»; 8f 11 B): el rótulo del campo de lo de más en la hoja «Cuánto pago al mes» (shBudget).

Qué mide:
  - el diccionario: f_budget dice «Lo de más, a tus deudas» en español y «Extra, toward your debts» en inglés (tabla T1);
  - la pantalla: Deudas › «Cambiar mi pago» abre la hoja, y el rótulo del campo (label for=bAmt) dice eso, en los dos idiomas;
  - 65-Q12: el resto del inglés sigue con «on top»: sh_budget_freed, wz2_b_nz y la frase de Tu plan no se tocan aquí (se informa solo
    que en inglés queda alguna frase con «on top»).
Control: la hoja abre y tiene el campo bAmt.
Con la v7.64 falla: «Lo de más, al mes» / «On top, a month».
Mutante que tiene que agarrar: el inglés de 6l F («On top, toward your debts») en vez del de 8f 11 B.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, diccionario, EST, a_pestana, esperar  # noqa: E402

ESPERA = {'es': 'Lo de más, a tus deudas', 'en': 'Extra, toward your debts'}


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, est=EST(lang=lang))
        d = await diccionario(pg)
        R[f'ok_{lang}_diccionario'] = bool(d) and d[lang].get('f_budget') == ESPERA[lang]
        R[f'info_{lang}_f_budget'] = d and d[lang].get('f_budget')
        if lang == 'en':
            R['info_en_on_top_sigue'] = sorted(k for k, v in d['en'].items() if isinstance(v, str) and 'on top' in v)[:8]
        await a_pestana(pg, 'debts')
        await pg.click('#view [data-action=budget]'); await esperar(pg, 700)
        rot = await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const l=s.querySelector('label[for=bAmt]');return l?l.textContent.replace(/[\\u00a0\\u202f]/g,' ').trim():null}")
        R[f'ok_control_{lang}_hoja_con_campo'] = rot is not None
        R[f'info_{lang}_rotulo'] = rot
        R[f'ok_{lang}_rotulo_en_pantalla'] = rot == ESPERA[lang]
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p30', caso)
