"""t65-p2wz · spec 6n.9 f (65-P4 A, Wilmer 20 oct, 01:56:57Z; maqueta O, LENGUAJE 19): el paso 2 de Armá tu plan con la cajita de los pagos.

Lo que pide el spec:
  - en vez de la frase «Tus pagos suman {mins} al mes. Eso ya está contado.» (wz2_fact; con una deuda, wz2_fact_one_card / _loan), una cajita:
    rótulo «Tus pagos» (wz5_row_mins; con una sola deuda, «Tu mínimo» row_mins_card o «Tu cuota» row_mins_loan), el monto y debajo
    «al mes, ya está contado» (clave nueva wz2_counted; EN «a month, already counted»);
  - la pregunta corta: «¿Cuánto más podés pagar cada mes?» / «How much more can you pay each month?» (wz2_h del anexo A, sin {mins});
  - wz2_fact, wz2_fact_one_card y wz2_fact_one_loan se borran del diccionario.
Qué mide, en ES y EN: tres deudas (₡15,000 + ₡12,000 + ₡8,000 = ₡35,000), una tarjeta sola (₡15,000) y un préstamo solo (₡40,000);
la cajita con su rótulo, el monto del modelo (la suma de los mínimos, escrita aquí) y la línea de abajo; el monto sale una sola vez antes
del campo (la ayuda de debajo del campo es la de la v7.64);
la pregunta corta; ninguna frase wz2_fact; a 320 y a 440 la cajita entra en la pantalla y el monto no se corta.
Control: el paso 2 se dibuja (su rótulo de arriba, wz2_eb, y el campo).
Con la v7.64 falla: no hay cajita, la pregunta lleva el monto y están las tres frases. Mutantes: «Tus pagos» con una sola deuda; la pregunta con el monto.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, estado, deuda, diccionario, esperar, t  # noqa: E402

TX = {'es': {'wz2_counted': 'al mes, ya está contado', 'wz2_h': '¿Cuánto más podés pagar cada mes?',
             'rot': {'varias': 'Tus pagos', 'card': 'Tu mínimo', 'loan': 'Tu cuota'}},
      'en': {'wz2_counted': 'a month, already counted', 'wz2_h': 'How much more can you pay each month?',
             'rot': {'varias': 'Your payments', 'card': 'Your minimum payment', 'loan': 'Your installment'}}}
CASOS = {
    'varias': ([deuda('a', 'Tarjeta', 'card', 300000, 15000, 5, apr=36), deuda('b', 'Visa', 'card', 200000, 12000, 15, apr=30),
                deuda('c', 'Préstamo', 'loan', 400000, 8000, 25, apr=20)], '₡35,000'),
    'card': ([deuda('a', 'Tarjeta', 'card', 300000, 15000, 5, apr=36)], '₡15,000'),
    'loan': ([deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20)], '₡40,000'),
}
LEER = r"""()=>{const s=document.querySelector('.wiz');if(!s)return null;const n=x=>(x||'').replace(/[  ]/g,' ').trim();
  const c=s.querySelector('.cajita');const r=c?c.getBoundingClientRect():null;const num=c&&c.querySelector('.num');
  const inp=s.querySelector('input'),rg=document.createRange();rg.setStart(s,0);if(inp)rg.setEndBefore(inp);
  return {eb:n((s.querySelector('.eyebrow')||{}).textContent),campo:!!inp,h1:n((s.querySelector('h1')||{}).textContent),txt:n(s.innerText),antes:n(rg.toString()),
    caj:c?{rot:n((c.querySelector('.eyebrow')||{}).textContent),num:n(num&&num.textContent),sub:n((c.querySelector('.sub')||{}).textContent),
      l:r.left,r:r.right,numCorta:num?num.scrollWidth>num.clientWidth+1:null}:null,ancho:innerWidth}}"""


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        T = TX[lang]
        for k, (ds, monto) in CASOS.items():
            for W, H in ((440, 956), (320, 568)):
                ctx, pg, errs = await nueva(W, H, est=estado(ds, lang=lang))
                if k == 'varias' and W == 440:
                    d = await diccionario(pg)
                    R[f'ok_{lang}_wz2_counted_en_el_diccionario'] = bool(d) and d[lang].get('wz2_counted') == T['wz2_counted']
                    R[f'ok_{lang}_wz2_h_corta_en_el_diccionario'] = bool(d) and d[lang].get('wz2_h') == T['wz2_h']
                    R[f'ok_{lang}_sin_wz2_fact'] = bool(d) and not any(x in d[lang] for x in ('wz2_fact', 'wz2_fact_one_card', 'wz2_fact_one_loan'))
                await pg.evaluate("()=>{wizOpen();wiz.step=2;wizDir='none';render()}"); await esperar(pg, 500)
                x = await pg.evaluate(LEER)
                kk = f'{lang}_{k}_{W}'
                R[f'info_{kk}'] = x
                eb = await t(pg, 'wz2_eb')
                R[f'ok_control_{kk}_paso_2'] = bool(x) and x['eb'] == eb and x['campo']
                if not x:
                    continue
                c = x['caj']
                R[f'ok_{kk}_cajita'] = bool(c) and c['rot'] == T['rot'][k] and c['num'] == monto and c['sub'] == T['wz2_counted']
                R[f'ok_{kk}_pregunta_corta'] = x['h1'] == T['wz2_h']
                R[f'ok_{kk}_el_monto_una_vez'] = x['antes'].count(monto) == 1   # antes del campo (la ayuda de debajo del campo, «¿Escribiste el total?…», es de la v7.64 y no cambia)
                R[f'ok_{kk}_sin_ya_esta_contado_en_frase'] = ('Eso ya está contado' not in x['txt']) and ('That is already counted' not in x['txt'])
                R[f'ok_{kk}_cajita_dentro_y_sin_cortar'] = bool(c) and c['l'] >= 0 and c['r'] <= x['ancho'] and c['numCorta'] is False
                R[f'errores_{kk}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p2wz', caso)
