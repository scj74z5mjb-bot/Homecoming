"""t06-anchos · spec 6t.6 «Pruebas»: «a 320, de noche y en inglés, sin cortes».

Combinaciones: 320 × 568 en español de noche, en inglés de noche, en español de día y en inglés de día; y 390 × 844 en español de noche.
Riteve marcado el 28 oct 2026 con «El que pasó», reloj 15 dic 2026. Con la pregunta abierta (la medida es la de pruebas/v7702/t13-hojas.py):
  · dentro: ningún texto, botón ni dibujo de la hoja se sale de la pantalla a lo ancho, y ni la página ni la hoja se corren de lado;
  · sin cortar: ningún texto se sale de su caja ni queda escondido por overflow o «…»;
  · la línea de 6t.6 se ve entera en un elemento visible, y los dos botones también (texto exacto, visibles);
  · los dos botones calzan: uno debajo del otro con el mismo borde izquierdo y el mismo ancho, o uno al lado del otro con el mismo arriba
    y el mismo alto (1 px);
  · el dibujo del recibo es el mismo de la hoja del gasto en ese tema (de noche, el de noche);
  · «Sí» con el fondo albaricoque de «Ya lo pagué» de ese tema, «No» con el de un botón suave de ese tema.
Con la v7.70.1 y la v7.70.2 falla (no hay pregunta).
"""
import importlib.util, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (RIT_PASO, LINEA_ES, SI_ES, NO_ES, LINEA_EN, SI_EN, NO_EN, NORM, est_con, reloj, ir, abrir_gasto, hoja, es_otra,  # noqa: E402
                    tocar_ya_lo_pague, fondo_suave, solo_este)

_s = importlib.util.spec_from_file_location('t13_v7702', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7702', 't13-hojas.py'))
t13 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t13)

DIA = '2026-12-15'
COMBOS = [(320, 568, 'es', 'dark'), (320, 568, 'en', 'dark'), (320, 568, 'es', 'light'), (320, 568, 'en', 'light'), (390, 844, 'es', 'dark')]

MARCAR = r"""([L,A,B])=>{""" + NORM + r"""const S_=document.getElementById('sheetBody');if(!S_)return null;
  const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
  const linea=[...S_.querySelectorAll('*')].filter(e=>vis(e)&&N(e.textContent).includes(L)).length>0;
  let n=0;for(const b of S_.querySelectorAll('button,[role=button]')){const t=N(b.textContent);if((t===A||t===B)&&vis(b)){b.setAttribute('data-v7703b','1');n++;}}
  return {linea,botones:n}}"""


async def caso(nueva):
    R = {}
    for W, H, lang, tema in COMBOS:
        c = f'{W}_{lang}_{"noche" if tema == "dark" else "dia"}'
        L, A, B = (LINEA_ES, SI_ES, NO_ES) if lang == 'es' else (LINEA_EN, SI_EN, NO_EN)
        est = est_con(RIT_PASO, lang=lang, theme=tema)
        ctx, pg, errs = await nueva(W, H, est=est, tema=tema, reloj=reloj(DIA))
        await ir(pg, 'savings')
        await abrir_gasto(pg, 'rv')
        h0 = await hoja(pg)
        apricot = next((b['css']['bg'] for b in (h0 or {}).get('botones', []) if b['action'] == 'yearly-paid'), None)
        recibo = ((h0 or {}).get('imgs') or [None])[0]
        R[f'ok_control_{c}_ofrece_ya_lo_pague'] = await tocar_ya_lo_pague(pg, 'rv')
        h = await hoja(pg)
        R[f'ok_{c}_pregunta_sale'] = es_otra(h, L, A, B)
        mk = await pg.evaluate(MARCAR, [L, A, B])
        R[f'ok_{c}_linea_visible'] = bool(mk) and mk['linea']
        R[f'ok_{c}_dos_botones_visibles'] = bool(mk) and mk['botones'] == 2
        M = await pg.evaluate(t13.MEDIR, [None, '[data-v7703b="1"]'])
        if not M:
            R[f'ok_{c}_hoja_abierta'] = False
        else:
            R[f'info_{c}_medidas'] = {x: M[x] for x in ('ancho', 'scroll', 'hoja_scroll', 'fuera', 'cortado', 'botones')}
            R[f'ok_{c}_dentro'] = not M['fuera'] and M['scroll'] <= M['ancho'] + 0.5 and M['hoja_scroll'][0] <= M['hoja_scroll'][1] + 1
            R[f'ok_{c}_sin_cortar'] = not M['cortado']
            R[f'ok_{c}_botones_calzan'] = t13.calzan(M['botones'])
        R[f'ok_{c}_dibujo_del_recibo_del_tema'] = bool(recibo) and recibo in (h or {}).get('imgs', [])
        bt = {b['texto']: b['css']['bg'] for b in (h or {}).get('botones', [])}
        suave = await fondo_suave(pg)
        R[f'info_{c}_fondos'] = {'si': bt.get(A), 'no': bt.get(B), 'albaricoque': apricot, 'suave': suave}
        R[f'ok_{c}_si_albaricoque'] = bool(apricot) and bt.get(A) == apricot
        R[f'ok_{c}_no_suave'] = bool(suave) and bt.get(B) == suave and suave != apricot
        R[f'errores_{c}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t06-anchos', caso)
