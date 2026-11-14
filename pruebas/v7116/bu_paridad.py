"""bu_paridad.py · v7.116, spec 6bu.11 y 6bu.15 punto 17: las trece claves nuevas en ES y EN con el texto exacto, y pruebas/v798/pct.py en verde. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código. Los textos esperados están en _c116.TX, copiados de 6bu.11 (la
prueba comprueba al cargar que cada uno aparece tal cual en la sección 6bu.11 del spec, para que una copia mal hecha no pase callada).

Casos (SOLO=caso):
 Falla con la v7.115:
  p17_claves   I18N.es[k] e I18N.en[k] existen y son exactamente el texto de 6bu.11, para las trece claves; las demás claves no cambian de cantidad
               de un idioma al otro (paridad 1:1: las claves de es y de en son las mismas).
 Control (pasa con la v7.115 y con la v7.116):
  p17_pct      pruebas/v798/pct.py (con la carpeta de la app) sale con código 0. Mutante: «{apr} %» con espacio en min_mo_card.
  p17_viejas   ob_err, wz_err_due y sh_debt_budget_up siguen con el texto que cita el spec.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_paridad.py   (APPDIR=copia; V115=carpeta)
"""
import os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
SPEC = os.path.join(AQUI, '..', '..', 'docs', 'HOMECOMING-v7-SPEC.md')
_s = open(SPEC, encoding='utf-8').read()
_s = _s[_s.index('### 6bu.11'):_s.index('### 6bu.12')]
for _l in ('es', 'en'):
    for _k in C.NUEVAS:
        assert C.TX[_l][_k] in _s, ('el texto de la prueba no está en 6bu.11', _l, _k)


async def c_claves(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, None)
    I = await pg.evaluate("()=>({es:I18N.es,en:I18N.en})")
    for k in C.NUEVAS:
        for l in ('es', 'en'):
            C.ok(R, f'{l}_{k}', I[l].get(k) == C.TX[l][k], {'app': I[l].get(k), 'spec': C.TX[l][k]})
    C.ok(R, 'mismas_claves_en_es_y_en', set(I['es']) == set(I['en']), sorted(set(I['es']) ^ set(I['en']))[:20])
    R['errores'] = errs; await ctx.close()
    return R


async def c_viejas(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, None)
    I = await pg.evaluate("()=>I18N.es")
    for k in ('ob_err', 'wz_err_due', 'sh_debt_budget_up'):
        C.ok(R, f'control_{k}', I.get(k) == C.TX['es'][k], I.get(k))
    R['errores'] = errs; await ctx.close()
    return R


async def c_pct(b):
    R = {}
    p = subprocess.run([sys.executable, os.path.join(AQUI, '..', 'v798', 'pct.py'), os.path.abspath(C.APPDIR)], cwd=os.path.join(AQUI, '..'), env=dict(os.environ),
                       capture_output=True, text=True, timeout=900)
    R['info_salida'] = (p.stdout or '')[-600:] + (p.stderr or '')[-400:]
    C.ok(R, 'control_pct_py_en_verde', p.returncode == 0, p.returncode)
    return R


CASOS = [('p17_claves', c_claves), ('p17_viejas', c_viejas), ('p17_pct', c_pct)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_paridad.py (spec 6bu.11; 6bu.15 punto 17)')
