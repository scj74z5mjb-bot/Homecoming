"""Hace copias de la v7.116 (Homecoming 6d1f6e2d) con MI regla de H9 y dos mutantes de mi regla.
Mi regla, desde la decisión de Wil: D = lo que dice «Más al mes» (money redondea con Math.round, y ||0);
«Va al plan» = la mitad de D hacia abajo, escrita como (D - D%2)/2; «Para vos» = D - eso.
simulate sigue con S.budget + amt/2 (no se votó cambiarlo)."""
import os, shutil, sys
S = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(S, 'v7116', 'app')
html = open(os.path.join(src, 'index.html'), encoding='utf-8').read()
viejo = "const amt=S.salary*wiPct($('wAmt').value)/100,half=amt/2;const R=simulate(S.debts,S.budget+half,S.method);const n=Math.max(0,P.months-R.months);out=!P.ok||!R.ok?t('wi_no_plan'):C([[t('wi_more'),money(amt)],[t('wi_plan'),money(half)],[t('wi_yours'),money(half)],"
assert html.count(viejo) == 1, html.count(viejo)
def nueva(D, aPlan, aVos):
    return ("const amt=S.salary*wiPct($('wAmt').value)/100,half=amt/2,rvD=" + D + ",rvPlan=" + aPlan + ",rvVos=" + aVos +
            ";window.__rv={amt,half,D:rvD,plan:rvPlan,vos:rvVos,budget:S.budget};const R=simulate(S.debts,S.budget+half,S.method);const n=Math.max(0,P.months-R.months);out=!P.ok||!R.ok?t('wi_no_plan'):C([[t('wi_more'),money(amt)],[t('wi_plan'),money(rvPlan)],[t('wi_yours'),money(rvVos)],")
VAR = {
    'mia':      ("(Math.round(amt)||0)", "(rvD-rvD%2)/2", "rvD-rvPlan"),
    'mut_ceilD': ("(Math.ceil(amt)||0)", "(rvD-rvD%2)/2", "rvD-rvPlan"),      # D con ceil en vez de round
    'mut_vosHalf': ("(Math.round(amt)||0)", "(rvD-rvD%2)/2", "Math.ceil(half)"),  # Para vos = ceil(amt/2)
    'mut_floorHalf': ("(Math.round(amt)||0)", "Math.floor(half)", "rvD-rvPlan"),  # plan = floor(amt/2) (el arreglo anterior en colones)
}
for nombre, (D, a, b) in VAR.items():
    dst = os.path.join(S, 'apps', nombre)
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    h2 = html.replace(viejo, nueva(D, a, b))
    assert h2.count('window.__rv=') == 1
    open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(h2)
    print('hecho', nombre)
