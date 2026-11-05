"""k18-camino-cajitas · spec 6r.13 (v7.66.7; Wilmer, 27 oct 07:34:40Z, tarjeta: «Dos cajitas»), y desde la v7.101 spec 6ba.9 1 b (Wilmer, 5 nov 07:41:27Z): «Semanas con pagos» y «Pagos anotados» pasan de dos cajitas a dos filas (#wayRows .runway). El nombre del archivo se queda.

Qué mide, en la hoja «Cuánto del camino llevás» (shWay) con los datos de ejemplo, a 440 × 956, 390 × 844, 360 × 640 y 320 × 568, de día y de noche,
en español, y a 390 también en inglés:
  · ya no hay cajitas (.cajita) en la hoja (v7.101; antes pedía que no hubiera filas sueltas .runway: 6ba.9 1 b las quiere);
  · hay dos filas: la primera con el rótulo t('active_weeks') y el número activeWeeks(), la segunda con t('pay_count') y S.payments.length;
  · a cualquier ancho van en columna (la segunda debajo de la primera; antes, desde 360, en una fila), con los números en la misma columna a la derecha (±1 px);
  · las dos quedan dentro de la hoja (ningún borde afuera);
  · la barra y la línea de lo pagado siguen ahí, arriba de las filas, y la nota (prog_sub) abajo.
Con la v7.66.6 (bcd0e06) y con la v7.100 falla. Escrita por quien construye (regla 12): lo esperado sale del spec 6r.13 y de la maqueta que eligió Wilmer.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import esperar, solo_este, EST  # noqa: E402

MIDE = r"""()=>{const s=document.getElementById('sheet'),sb=s.getBoundingClientRect();const cj=[...s.querySelectorAll('#wayRows .runway')];
 const bar=s.querySelector('.bar.thick'),body=s.querySelector('p.body'),hint=s.querySelector('p.hint');
 return {cajitas:s.querySelectorAll('.cajita').length,n:cj.length,
  cajas:cj.map(c=>{const r=c.getBoundingClientRect(),nm=c.querySelector('strong');return {lab:(c.firstElementChild||{}).textContent||'',num:nm?nm.textContent.trim():'',
   top:r.top,bottom:r.bottom,left:r.left,right:r.right,numRight:nm?nm.getBoundingClientRect().right:null}}),
  esp:{w:t('active_weeks'),p:t('pay_count'),nw:String(activeWeeks()),np:String(S.payments.length)},
  sheet:{left:sb.left,right:sb.right},bar:bar?bar.getBoundingClientRect().bottom:null,body:body?body.getBoundingClientRect().bottom:null,hint:hint?hint.getBoundingClientRect().top:null}}"""


async def caso(nueva):
    R = {}
    vueltas = [(W, H, tema, 'es') for W, H in ((440, 956), (390, 844), (360, 640), (320, 568)) for tema in ('light', 'dark')] + [(390, 844, 'dark', 'en')]
    for W, H, tema, lang in vueltas:
        k = f'{W}x{H}_{tema}_{lang}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(theme=tema))
        await pg.evaluate("(l)=>{loadDemo('base');S.lang=l;S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,progress:1};save(true);tab='progress';render();shWay()}", lang)
        await esperar(pg, 1200)
        m = await pg.evaluate(MIDE)
        R[f'info_{k}'] = m
        c = m['cajas']
        R[f'ok_control_{k}_hay_pagos'] = m['esp']['np'] not in ('', '0')
        R[f'ok_{k}_sin_cajitas'] = m['cajitas'] == 0
        R[f'ok_{k}_dos_filas'] = m['n'] == 2
        if m['n'] == 2:
            R[f'ok_{k}_rotulos_y_numeros'] = (c[0]['lab'].strip(), c[0]['num'], c[1]['lab'].strip(), c[1]['num']) == (m['esp']['w'], m['esp']['nw'], m['esp']['p'], m['esp']['np'])
            R[f'ok_{k}_en_columna'] = c[1]['top'] >= c[0]['bottom'] - .5
            R[f'ok_{k}_numeros_en_la_misma_columna'] = abs(c[0]['numRight'] - c[1]['numRight']) <= 1
            R[f'ok_{k}_dentro_de_la_hoja'] = all(x['left'] >= m['sheet']['left'] and x['right'] <= m['sheet']['right'] for x in c)
            R[f'ok_{k}_barra_y_linea_arriba_nota_abajo'] = None not in (m['bar'], m['body'], m['hint']) and m['bar'] <= c[0]['top'] and m['body'] <= c[0]['top'] + .5 and m['hint'] >= max(x['bottom'] for x in c) - .5
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k18-camino-cajitas', caso)
