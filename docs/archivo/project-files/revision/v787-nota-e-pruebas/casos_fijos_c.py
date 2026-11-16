# Casos a mano de la nota E (6ad.2, ef0178af: G repartido por fecha desde el 16), en 2883cd89 y ce596867; lee también la hoja de la quincena. Solo lee.
# Uso: CHROME=... PRUEBAS=<pruebas> python casos_fijos.py <carpeta-de-la-app>   (una app por corrida: el ayudante sirve la de sys.argv[1])
import asyncio, json, os, sys
PRUEBAS = os.environ['PRUEBAS']
for d in ('v765', 'v764', 'lista6l'): sys.path.insert(0, os.path.join(PRUEBAS, d))
from _v765 import deuda, estado  # noqa: E402
from _v764 import hacer_nueva, CHROME  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modelo_v787c import modelo  # noqa: E402

# Lo básico ₡800,000 (₡400,000 por mitad), sin ahorro ni gastos del año. Primera quincena a1 = ₡1,000,000.
BASE = dict(salary=1050000, essentials=800000, a1=1000000, payday=30, debts=[], gastos=[])
CASOS = [
    # nota E (6ad.2, ef0178af): G repartido por fecha. q1 = a1 − s1; con salary 1,300,000 y a1 650,000: q1 ₡250,000 y q2 ₡250,000.
    ('E_otros_antes_del_16_hoy_16', '2026-10-16', dict(salary=1300000, a1=650000, gastos=[('2026-10-10', 372000, 'otros')])),
    ('foto_otros_el_10', '2026-10-20', dict(gastos=[('2026-10-10', 100000, 'otros')])),
    ('foto_otros_el_10_y_el_20', '2026-10-20', dict(gastos=[('2026-10-10', 100000, 'otros'), ('2026-10-20', 200000, 'otros')])),
    ('pago_24_gasto_del_26_sep', '2026-10-20', dict(payday=24, salary=1300000, a1=650000, gastos=[('2026-09-26', 350000, 'otros')])),
    ('pago_24_hoy_26_ventana_vacia', '2026-10-26', dict(payday=24, salary=1300000, a1=650000, gastos=[('2026-10-10', 100000, 'otros'), ('2026-10-25', 300000, 'otros')])),
    ('pago_16_hoy_20_ventana_vacia', '2026-10-20', dict(payday=16, salary=1300000, a1=650000, gastos=[('2026-10-10', 200000, 'otros'), ('2026-10-17', 300000, 'otros')])),
    ('pago_16_hoy_16', '2026-10-16', dict(payday=16, salary=1300000, a1=650000, gastos=[('2026-10-16', 100000, 'otros')])),
    ('pago_15_hoy_20_un_dia', '2026-10-20', dict(payday=15, salary=1300000, a1=650000, gastos=[('2026-10-10', 100000, 'otros'), ('2026-10-15', 200000, 'otros'), ('2026-10-17', 300000, 'otros')])),
    ('basico_se_pasa_despues_del_16', '2026-10-20', dict(salary=1300000, a1=650000, gastos=[('2026-10-10', 700000, 'comida'), ('2026-10-20', 200000, 'comida')])),
    ('basico_se_pasa_en_las_dos', '2026-10-20', dict(salary=1300000, a1=650000, gastos=[('2026-10-10', 900000, 'comida'), ('2026-10-20', 100000, 'comida'), ('2026-10-18', 50000, 'otros')])),
    ('otros_el_10_y_basico_se_pasa_el_20', '2026-10-20', dict(salary=1300000, a1=650000, gastos=[('2026-10-10', 50000, 'otros'), ('2026-10-10', 700000, 'comida'), ('2026-10-20', 200000, 'comida')])),
    ('hoy_16_gasto_del_15', '2026-10-16', dict(salary=1300000, a1=650000, gastos=[('2026-10-15', 100000, 'otros')])),
    ('feb_28_pago_31_gasto_31_ene', '2027-02-28', dict(payday=31, salary=1300000, a1=650000, gastos=[('2027-01-31', 50000, 'otros'), ('2027-02-20', 100000, 'otros')])),
    ('dia_15_igual_que_antes', '2026-10-15', dict(salary=1300000, a1=650000, gastos=[('2026-10-10', 300000, 'otros')])),
    ('dia_10_igual_que_antes', '2026-10-10', dict(salary=1300000, a1=500000, gastos=[('2026-10-05', 250000, 'otros')])),
]
PONER = r"""(c)=>{closeSheet(true);S.salary=c.salary;S.essentials=c.essentials;S.payday=c.payday;S.payments=[];S.fund={balance:0,monthly:0};S.yearly=[];
  S.debts=c.debts.map(([id,name,type,balance,apr,min,due])=>({id,onb:false,name,type,balance,apr,min,due,ins:0}));S.budget=S.debts.reduce((a,d)=>a+d.min,0);
  S.pro={on:false,g:c.gastos.map(([d,a,k],i)=>({id:'f'+i,d,a,k,g:k==='otros'?'q':'b',m:'',src:'mano'})),q:{on:true,a:c.a1}};save();tab='savings';render(true);
  const Q=proQuin(),n=s=>s==null?null:String(s).replace(/\s+/g,' ').trim(),tx=q=>{const e=document.querySelector(q);return e?n(e.textContent):null;};
  const o={free:freeCash(),G:bgState().G,left:leftNow(),payLast:localISO(paydays().last),hoy:localISO(),q1:Q&&Q.q1,q2:Q&&Q.q2,G1:Q?(Q.G1===undefined?null:Q.G1):null,G2:Q?(Q.G2===undefined?null:Q.G2):null,q1p:Q&&Q.q1p,q2p:Q&&Q.q2p,move:Q&&Q.move,short:Q&&Q.short,
    primera:tx('#pfQ1 .num'),segunda:tx('#pfQ2 .num'),frase:tx('#pfQPh'),arriba:tx('#moneyCard .eyebrow')+' '+tx('#moneyCard .big')};
  if(Q){shQuin();const rows=q=>[...document.querySelectorAll(q+' .runway')].map(r=>[n(r.children[0].textContent),n(r.children[1].textContent)]);o.hoja1=rows('#pfQB1');o.hoja2=rows('#pfQB2');o.hojaFrase=tx('#sheet .pf-mv')||tx('.sheet .pf-mv');closeSheet(true);}
  return o;}"""


async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        for nombre, dia, cambios in CASOS:
            c = {**BASE, **cambios}
            ctx, pg, errs = await nueva(390, 844, est=estado([deuda('a', 'A', 'card', 1000, 100, 5)], [], name='Ana', nameAsked=True), reloj=dia + 'T10:00:00-06:00')
            r = await pg.evaluate(PONER, c); r['errores'] = list(errs)
            g = {'salary': c['salary'], 'essentials': c['essentials'], 'pro': {'g': [{'d': d, 'a': a, 'k': k} for d, a, k in c['gastos']], 'q': {'on': True, 'a': c['a1']}}}
            m = modelo(g, r['hoy'], r['payLast'], r['free'], r['q1'], r['q2']) if r['q1'] is not None else {}
            dif = {k: [r.get(k), m.get(k)] for k in ('G1', 'G2', 'q1p', 'q2p', 'move', 'short') if m and r.get(k) is not None and r.get(k) != m.get(k)}
            out[nombre] = {'dia': dia, **r, 'modelo': {k: m.get(k) for k in ('G1', 'G2', 'q1p', 'q2p', 'move', 'short', 'nombre1', 'nombre2')}, 'difiere_del_modelo': dif}
            await ctx.close()
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))

asyncio.run(main())
