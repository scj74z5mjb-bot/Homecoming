"""v7100/pegar-oculto.py · decisión de Wilmer del 4 nov 21:19Z (tarjeta P102): «Pegar lo del banco» se esconde en la beta. El botón solo existe
cuando window.HC_PEGAR===true está puesto antes de cargar la app.

En Tu plata, con tres estados que en la v7.99 muestran el botón (salario y lo básico anotados):
  · sin_pro    datos de ejemplo con el PRO apagado (6ad.1: «Pegar lo del banco» es gratis)
  · pro_b0     PRO prendido sin grupos (_v780.est_base)
  · pro_grupos PRO prendido con los montos de los grupos guardados (_v790.est)
  · ok_*_<estado>_sin_bandera   sin HC_PEGAR no hay [data-action=pf-paste] en la página, ni ningún botón visible con el texto de pf_paste
                                (I18N, texto que ya existía): falla con la v7.99
  · ok_*_<estado>_con_bandera   con HC_PEGAR=true hay un botón visible de pegar en Tu plata, y al tocarlo se abre la hoja (#pfTxt)
  · ok_control_*                el estado tiene salario y lo básico (en la v7.99 eso basta para que el botón salga)
A 390 × 844 en español y 320 × 568 en inglés, de día. Uso: python v7100/pegar-oculto.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import abrir, base_vacia, ejemplo, est, est_base, ir, esperar, ok, correr_uno  # noqa: E402

COMBOS = [(390, 844, 'light', 'es'), (320, 568, 'light', 'en')]
MIRAR = r"""(l)=>{const txt=(I18N[l].pf_paste||'').trim(),vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>2&&r.height>2&&s.visibility!=='hidden'&&s.display!=='none'&&+s.opacity>0};
  const pa=[...document.querySelectorAll('[data-action=pf-paste]')];
  const portexto=[...document.querySelectorAll('#view button,#view [role=button],#view a')].filter(e=>txt&&e.textContent.replace(/\s+/g,' ').trim()===txt);
  return {tab,salario:S.salary,basico:S.essentials,pro:!!(S.pro&&S.pro.on),pf_paste:pa.length,pf_paste_visibles:pa.filter(vis).length,
    por_texto_visibles:portexto.filter(vis).length,texto:txt}}"""


async def mirar(b, R, k, W, H, tema, lang, nombre, pegar):
    hacer = {'sin_pro': base_vacia(lang), 'pro_b0': est_base(), 'pro_grupos': est(lang)}[nombre]
    ctx, pg, errs = await abrir(b, W, H, hacer, tema, lang, pegar=pegar)
    try:
        if nombre == 'sin_pro':
            await ejemplo(pg, tips={'today': True, 'debts': True, 'money': True, 'progress': True})
        await ir(pg, 'savings'); await esperar(pg, 400)
        await pg.evaluate("()=>{const s=document.getElementById('tourSkip'),c=document.getElementById('tour');if(s&&c&&!c.hidden)s.click()}")
        await esperar(pg, 400)
        m = await pg.evaluate(MIRAR, lang)
        ok(R, f'control_{k}_{nombre}_{"con" if pegar else "sin"}', m['tab'] == 'savings' and m['salario'] > 0 and m['basico'] > 0
           and m['pro'] == (nombre != 'sin_pro'), m)
        if not pegar:
            ok(R, f'{k}_{nombre}_sin_bandera', m['pf_paste'] == 0 and m['por_texto_visibles'] == 0, m)
        else:
            abre = None
            if m['pf_paste_visibles']:
                await pg.locator('#view [data-action=pf-paste]').first.click(); await esperar(pg, 700)
                abre = await pg.evaluate("()=>!!document.getElementById('pfTxt')&&document.getElementById('sheet').classList.contains('open')")
            ok(R, f'{k}_{nombre}_con_bandera', m['pf_paste_visibles'] > 0 and bool(abre), {**m, 'abre_la_hoja': abre})
    finally:
        R['errores'] += errs[:3]
        await ctx.close()


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in COMBOS:
        k = f'{W}_{tema}_{lang}'
        if os.environ.get('V7100_COMBOS') and k not in os.environ['V7100_COMBOS']:
            continue
        for nombre in ['sin_pro', 'pro_b0', 'pro_grupos']:
            for pegar in (False, True):
                await mirar(b, R, k, W, H, tema, lang, nombre, pegar)
    return R


if __name__ == '__main__':
    correr_uno('pegar-oculto', caso)
