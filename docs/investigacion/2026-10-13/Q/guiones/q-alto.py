# Alto de Tu plata (con el PRO y el «Ejemplo del PRO») y de Hoy a 390 × 844 con las áreas seguras del iPhone con la app instalada (47 px arriba y 34 abajo; ESTADO 7b, 7 oct).
# Tu plata: la P de hoy, la PF de ayer con lo elegido (la quincena como fila), la Q con las dos cajitas y la Q con «?q=fila». Hoy: la O con la hoja A y la Q (con el consejo al final).
# Como en pf-alto.py: para ver que las áreas seguras sí entran, el alto con ellas menos el alto sin ellas tiene que ser mayor o igual a 47 (si no, la inyección no hizo nada; pasó el 7 oct).
# Uso: python3 q-alto.py [--romper]   --romper mide sin las áreas seguras y lo compara contra lo medido con ellas: tiene que fallar.
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
ROMPER = '--romper' in sys.argv
MED = """()=>{const H=document.documentElement.scrollHeight,nav=document.querySelector('nav.tabs'),nh=nav?nav.getBoundingClientRect().height:0,top=parseFloat(getComputedStyle(document.documentElement).paddingTop)||0;
  const vis=innerHeight-nh,ids=['moneyCard','mnDuo','pfSpent','ppSpent','payOrder','pfQuin','ppQuin','fundCard','moneyTip','yearlyCard','pfQ1','pfQ2'],ult=ids.filter(i=>{const e=document.getElementById(i);return e&&e.getBoundingClientRect().bottom<=vis+.5}),
  q=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.top+scrollY),Math.round(r.height)]};
  return {H,nh:Math.round(nh),top,vis:Math.round(vis),enteros:ult,pago:q('#view .focus-card .big'),ya:q('#view [data-action=pay]'),tip:q('#moneyTip'),fin:q('#view .e1-endrow')}}"""
TU = [('P de hoy', 'P', None, '', 'pro'), ('PF de ayer con lo elegido (fila)', 'PF', PFVQ, '', 'pro'), ('Q con dos cajitas', 'Q', None, '', 'pro'), ('Q con ?q=fila', 'Q', None, '?q=fila', 'pro')]
HOY = [('Hoy con la hoja A (OA)', 'OA', None, '', 'o'), ('Hoy de la Q', 'Q', None, '', 'o')]
async def medir(b, m, v, qs, modo, tab, seguras):
    ctx, pg = await abrir(b, m, 390, 844, 'light', v=v, modo=modo, seguras=seguras, qs=qs, demo='pro' if (m != 'OA' and modo == 'pro') else 'base')
    await pg.evaluate("closeSheet(true);tab='%s';render();window.scrollTo(0,0)" % tab); await pg.wait_for_timeout(1500)
    r = await pg.evaluate(MED); e = list(pg.errs); await ctx.close(); return r, e
async def main(b):
    out = {}; errs = []; mal = []
    for tab, CASOS in (('savings', TU), ('today', HOY)):
        for nom, m, v, qs, modo in CASOS:
            con, e1 = await medir(b, m, v, qs, modo, tab, True); sin, e2 = await medir(b, m, v, qs, modo, tab, False); errs += e1 + e2
            out[nom] = {'tab': tab, 'con_areas': con, 'sin_areas': sin, 'pantallas': round(con['H'] / 844, 2)}
            dif = con['H'] - sin['H']
            if ROMPER: con = sin
            if con['top'] != 47 or con['H'] - sin['H'] < 47: mal.append(f'{nom}: las áreas seguras no entraron (arriba {con["top"]}, diferencia {con["H"] - sin["H"]})')
            c = out[nom]['con_areas']
            print(f'{nom:34s} alto {c["H"]} px ({out[nom]["pantallas"]} pantallas de 844) · sin áreas seguras {sin["H"]} (+{dif}) · enteros en la primera pantalla: {c["enteros"]}' + (f' · pago {c["pago"]} «Ya pagué» {c["ya"]} consejo {c["tip"]} fin {c["fin"]}' if tab == 'today' else ''))
    p = out['P de hoy']['con_areas']['H']
    for k in ('PF de ayer con lo elegido (fila)', 'Q con dos cajitas', 'Q con ?q=fila'): print(f'   {k}: {out[k]["con_areas"]["H"] - p:+d} px contra la P de hoy')
    a, q = out['Hoy con la hoja A (OA)']['con_areas'], out['Hoy de la Q']['con_areas']
    if not ROMPER and (a['pago'] != q['pago'] or a['ya'] != q['ya']): mal.append(f'el consejo movió el pago o «Ya pagué»: {a["pago"]} {a["ya"]} contra {q["pago"]} {q["ya"]}')
    os.makedirs(f'{SP}/salidas', exist_ok=True); json.dump(out, open(f'{SP}/salidas/q-alto.json', 'w'), ensure_ascii=False, indent=1)
    print('romper:', ROMPER, '| problemas:', mal or 'ninguno', '| errores de consola:', errs[:2] or 'ninguno')
    ok = (not mal and not errs) if not ROMPER else bool(mal)
    print('OK' if ok else 'FALLA'); return ok
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
