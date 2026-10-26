"""k12-paso5 · spec 6r.4 l: en Armá tu plan, paso 5, «Y apartás ₡… al mes para tu ahorro de emergencia.» pasa a una caja del paso 5, como «Empezás por»:
«Ahorro al mes · ₡…».

Estado: EST de _v764 (ahorro al mes ₡20,000; tres deudas). Modelo: el ahorro al mes del plan (wiz.fund, el del paso 3) = ₡20,000.
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - una caja .wz-card con «Ahorro al mes» (EN «Savings a month») arriba y «₡20,000» debajo, con la misma letra que «Empezás por» (rótulo y número) y del
    mismo ancho que esa caja (±1);
  - la frase de antes («Y apartás ₡20,000 al mes…» / «And you set aside…») ya no está;
  - con el ahorro al mes en 0, ni la caja ni la frase;
  - dentro de la pantalla.
Con la v7.66.1 (19f379c) falla: está la frase.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, esperar, solo_este  # noqa: E402

TX = {'es': {'rot': 'Ahorro al mes', 'vieja': 'Y apartás'}, 'en': {'rot': 'Savings a month', 'vieja': 'And you set aside'}}
MIDE = r"""(rot)=>{const n=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const v=document.getElementById('view');
 const cards=[...v.querySelectorAll('.wz-card')];const f=cards.find(c=>{const k=c.querySelector('.wz-k');return k&&n(k.textContent)===rot});const s=v.querySelector('.wz-starts');
 const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.right]};const fs=e=>e?getComputedStyle(e).fontSize+' '+getComputedStyle(e).fontWeight:null;
 return {hay:!!f,valor:f&&f.querySelector('.wz-v')?n(f.querySelector('.wz-v').textContent):null,ancho:f?R(f):null,ancho_empezas:s?R(s):null,
  letra:f?[fs(f.querySelector('.wz-k')),fs(f.querySelector('.wz-v'))]:null,letra_empezas:s?[fs(s.querySelector('.wz-k')),fs(s.querySelector('.wz-v'))]:null,
  texto:n(v.innerText),dentro:f?R(f)[0]>=0&&R(f)[1]<=innerWidth:null}}"""


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        x = TX[lang]
        k = f'{W}_{lang}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang))
        await pg.evaluate("()=>{wizOpen();wiz.step=5;render()}"); await esperar(pg, 1200)
        m = await pg.evaluate(MIDE, x['rot'])
        R[f'info_{k}'] = {a: b for a, b in m.items() if a != 'texto'}
        R[f'ok_{k}_la_caja_ahorro_al_mes_20000'] = m['hay'] and m['valor'] == '₡20,000'
        R[f'ok_{k}_sin_la_frase'] = x['vieja'] not in m['texto']
        R[f'ok_{k}_misma_letra_que_empezas_por'] = m['letra'] is not None and m['letra'] == m['letra_empezas']
        R[f'ok_{k}_mismo_ancho_que_empezas_por'] = m['ancho'] is not None and m['ancho_empezas'] is not None and all(abs(a - b) <= 1 for a, b in zip(m['ancho'], m['ancho_empezas']))
        R[f'ok_{k}_dentro_de_la_pantalla'] = m['dentro'] is True
        await pg.evaluate("()=>{wiz.fund=0;render()}"); await esperar(pg, 900)
        m0 = await pg.evaluate(MIDE, x['rot'])
        R[f'ok_{k}_sin_ahorro_ni_caja_ni_frase'] = not m0['hay'] and x['vieja'] not in m0['texto']
        R[f'ok_control_{k}_la_medida_ve_la_caja_de_empezas_por'] = m['ancho_empezas'] is not None
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k12-paso5', caso)
