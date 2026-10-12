# PF4 · alto de Tu plata con el PRO y el «Ejemplo del PRO», a 390 × 844 con las áreas seguras del iPhone con la app instalada (47 px arriba y 34 abajo; ESTADO 7b, 7 oct).
# Mide la P de hoy y las tres opciones (A, B, C), y también lo que se ve en la primera pantalla: hasta dónde llega la vista sin bajar (844 − 47 − barra de pestañas con sus 34).
# Para ver que las áreas seguras sí entran: el alto con ellas menos el alto sin ellas tiene que ser 47 + lo que suma abajo (si no, la inyección no hizo nada; pasó el 7 oct).
# Uso: python3 pf-alto.py [--romper]   --romper mide sin las áreas seguras y lo compara contra lo medido con ellas: tiene que fallar.
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
ROMPER = '--romper' in sys.argv
CASOS = [('P de hoy', 'P', None), ('A', 'PF', 'pf4-a'), ('B', 'PF', 'pf4-b'), ('C', 'PF', 'pf4-c')]
MED = """()=>{const H=document.documentElement.scrollHeight,nav=document.querySelector('nav.tabs'),nh=nav?nav.getBoundingClientRect().height:0,top=parseFloat(getComputedStyle(document.documentElement).paddingTop)||0;
  const vis=innerHeight-nh,ids=['moneyCard','mnDuo','pfSpent','ppSpent','payOrder','pfQuin','ppQuin','fundCard','moneyTip','yearlyCard','pfShort'],ult=ids.filter(i=>{const e=document.getElementById(i);return e&&e.getBoundingClientRect().bottom<=vis+.5});
  return {H,nh:Math.round(nh),top,vis:Math.round(vis),enteros:ult}}"""
async def medir(b, m, var, seguras):
    ctx, pg = await abrir(b, m, 390, 844, 'light', v=VARS.get(var) if var else None, modo='pro', seguras=seguras)
    await pg.evaluate("closeSheet(true);tab='savings';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(1500)
    r = await pg.evaluate(MED); e = list(pg.errs); await ctx.close(); return r, e
async def main(b):
    out = {}; errs = []; mal = []
    for nom, m, var in CASOS:
        con, e1 = await medir(b, m, var, True); sin, e2 = await medir(b, m, var, False); errs += e1 + e2
        out[nom] = {'con_areas': con, 'sin_areas': sin, 'pantallas': round(con['H'] / 844, 2)}
        dif = con['H'] - sin['H']
        if ROMPER: con = sin
        if con['top'] != 47 or con['H'] - sin['H'] < 47: mal.append(f'{nom}: las áreas seguras no entraron (arriba {con["top"]}, diferencia {con["H"] - sin["H"]})')
        print(f'{nom:9s} alto {out[nom]["con_areas"]["H"]} px ({out[nom]["pantallas"]} pantallas de 844) · sin áreas seguras {sin["H"]} (+{dif}) · barra de pestañas {out[nom]["con_areas"]["nh"]} px · enteros en la primera pantalla: {out[nom]["con_areas"]["enteros"]}')
    p = out['P de hoy']['con_areas']['H']
    for k in ('A', 'B', 'C'): print(f'   {k}: {out[k]["con_areas"]["H"] - p:+d} px contra la P de hoy ({(out[k]["con_areas"]["H"] - p) / p * 100:+.0f} %)')
    os.makedirs(f'{SP}/salidas', exist_ok=True); json.dump(out, open(f'{SP}/salidas/pf-alto.json', 'w'), ensure_ascii=False, indent=1)
    print('romper:', ROMPER, '| problemas:', mal or 'ninguno', '| errores de consola:', errs[:2] or 'ninguno')
    ok = (not mal and not errs) if not ROMPER else bool(mal)
    print('OK' if ok else 'FALLA'); return ok
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
