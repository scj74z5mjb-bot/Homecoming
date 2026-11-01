"""c01-contrato · 6u.6 «Contrato para la prueba» y 6u.1: lo que el código tiene que exponer, y los colores (D4).

  · bgState, bgSave y BG_ARRIBA existen; BG_ARRIBA vale false (6u.1: «false es el valor de hoy»);
  · bgState() devuelve {ok, on, card, M, X, Sg, O, G, grp} (6ad.2 agrega on y card); grp trae los 5 en el orden de D1, cada uno {id, n, a, c, s, r};
    con ok falso y tarjeta, M = ess y G = máx(0, Sg − M) + O (6ad.2; reemplaza 6u.6 «con ok falso, G = 0»);
  · la tarjeta es #bgCard, cada cajita #bgCard [data-g="<id>"] (los 5 id, en ese orden), el número grande #bgCard .big;
  · tokens nuevos en :root --g-dorado … --g-violeta con los colores de D4, de día y de noche (y --cta no es ninguno de los cinco);
  · la maqueta: ₡800,000, quedan ₡279,100 y Gustitos −₡8,900 (6u.6, primer caso fijo).
Con la v7.70.4 falla: «bgState no existe» (ok_existe_bgState).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado  # noqa: E402

LLAVES = {'ok', 'on', 'card', 'M', 'X', 'Sg', 'O', 'G', 'grp'}   # 6ad.2 «Lo que devuelve bgState()»: on y card
LLAVES_GRP = {'id', 'n', 'a', 'c', 's', 'r'}
TOKENS_JS = r"""()=>{const o={};for(const k of ['dorado','verde','celeste','rosado','violeta']){o[k]=getComputedStyle(document.documentElement).getPropertyValue('--g-'+k).trim().toLowerCase()}
  const d=document.createElement('div');d.style.cssText='position:absolute;background:var(--cta)';document.body.appendChild(d);o.cta_rgb=getComputedStyle(d).backgroundColor;d.remove();
  const rgb=k=>{const e=document.createElement('div');e.style.cssText='position:absolute;background:var(--g-'+k+')';document.body.appendChild(e);const c=getComputedStyle(e).backgroundColor;e.remove();return c};
  o.rgb={};for(const k of ['dorado','verde','celeste','rosado','violeta'])o.rgb[k]=rgb(k);return o}"""


async def contrato(pg, R, est):
    R['ok_BG_ARRIBA_vale_false'] = await pg.evaluate("()=>BG_ARRIBA===false")
    # --- bgState()
    bs = await pg.evaluate("()=>bgState()")
    R['info_bgState'] = bs
    R['ok_bgState_llaves'] = isinstance(bs, dict) and LLAVES <= set(bs)
    R['ok_bgState_ok_true'] = bs.get('ok') is True
    R['ok_bgState_grp_en_orden_de_D1'] = [x.get('id') for x in bs.get('grp', [])] == IDS
    R['ok_bgState_grp_llaves'] = all(LLAVES_GRP <= set(x) for x in bs.get('grp', []))
    R['ok_bgState_maqueta'] = (bs.get('M'), bs.get('X'), bs.get('Sg'), bs.get('O'), bs.get('G')) == (800000, 279100, 520900, 0, 0)
    gus = next((x for x in bs.get('grp', []) if x.get('id') == 'gustos'), {})
    R['ok_bgState_gustos_menos_8900'] = gus.get('r') == -8900 and gus.get('s') == 98900 and gus.get('a') == 90000
    # B0 (los montos no suman lo básico): ok falso. 6ad.2 (reemplaza 6u.6 «con ok falso, G = 0»): con tarjeta (inc > 0 y ess > 0) la cuenta es la
    # de un solo grupo del tamaño de lo básico: M = ess = ₡800,000, Sg = ₡520,900, O = ₡300,000, X = M − Sg = ₡279,100 y
    # G = máx(0, Sg − M) + O = ₡300,000 (la tele del caso de 6ad.2), aunque el PRO esté prendido sin grupos válidos.
    e0 = est_base(grp=grp_de({**MAQUETA_A, 'casa': 1}), gastos=gastos_de(MAQUETA_S, '2026-10-26') + [gasto(99, '2026-10-27', 300000, OTROS)])
    await aplicar_estado(pg, e0, RELOJ)
    b0 = await pg.evaluate("()=>bgState()")
    R['info_bgState_B0'] = {k: b0.get(k) for k in ('ok', 'on', 'card', 'M', 'X', 'Sg', 'O', 'G')}
    R['ok_bgState_B0_ok_falso_y_G_de_6ad'] = (b0.get('ok') is False and b0.get('on') is True and b0.get('card') is True
                                             and (b0.get('M'), b0.get('Sg'), b0.get('O'), b0.get('X'), b0.get('G')) == (800000, 520900, 300000, 279100, 300000))
    await aplicar_estado(pg, est, RELOJ)


async def caso(nueva):
    R = {}
    est = est_base(grp=grp_de(MAQUETA_A), gastos=gastos_de(MAQUETA_S, '2026-10-26'))
    ctx, pg, errs = await nueva(est=est, arriba=False)
    D = await diccionario(pg)
    existe = await requiere(pg, R)
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 600)
    if existe:
        await contrato(pg, R, est)
    # --- la pantalla (se mide aunque falte bgState: así falla con el mensaje de lo que falta, «falta #bgCard»)
    await aplicar_estado(pg, est, RELOJ)
    ids = await pg.evaluate("()=>[...document.querySelectorAll('#bgCard [data-g]')].map(e=>e.getAttribute('data-g'))")
    R['ok_bgCard_existe'] = await pg.evaluate("()=>!!document.getElementById('bgCard')")
    R['ok_bgCard_cajitas_data_g_en_orden'] = ids == IDS
    R['ok_bgCard_big'] = (await pg.evaluate("()=>{const e=document.querySelector('#bgCard .big');return e?e.textContent.trim():null}")) == '₡279,100'
    R['ok_moneyCard_big'] = (await pg.evaluate("()=>{const e=document.querySelector('#moneyCard .big');return e?e.textContent.trim():null}")) == '₡250,000'
    # --- los colores (D4)
    for tema, idx in (('light', 0), ('dark', 1)):
        e = dict(est); e['theme'] = tema
        await aplicar_estado(pg, e, RELOJ)
        tk = await pg.evaluate(TOKENS_JS)
        esp = {c: COLOR_HEX[c][idx].lower() for c in COLORES}
        R[f'ok_tokens_{tema}'] = all(tk.get(c) == esp[c] for c in COLORES)
        if not R[f'ok_tokens_{tema}']:
            R[f'info_tokens_{tema}'] = {c: (tk.get(c), esp[c]) for c in COLORES if tk.get(c) != esp[c]}
        R[f'ok_cta_no_es_de_los_grupos_{tema}'] = tk['cta_rgb'] not in tk['rgb'].values()
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('c01-contrato', caso)
