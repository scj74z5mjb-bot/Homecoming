# Casos a mano de la frase de la quincena (6ad.2, «desde el 16»), en el código anterior y el nuevo. Solo lee.
# Uso: CHROME=... PRUEBAS=<pruebas> python casos_fijos.py <carpeta-de-la-app>   (una app por corrida: el ayudante sirve la de sys.argv[1])
import asyncio, json, os, sys
PRUEBAS = os.environ['PRUEBAS']
for d in ('v765', 'v764', 'lista6l'): sys.path.insert(0, os.path.join(PRUEBAS, d))
from _v765 import deuda, estado  # noqa: E402
from _v764 import hacer_nueva, CHROME  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

# Lo básico ₡800,000 (₡400,000 por mitad), sin ahorro ni gastos del año. Primera quincena a1 = ₡1,000,000.
BASE = dict(salary=1050000, essentials=800000, a1=1000000, payday=30, debts=[], gastos=[])
CASOS = [
    ('spec_foto_otros_300000', '2026-10-20', dict(gastos=[('2026-10-18', 300000, 'otros')])),
    ('spec_tele_100000', '2026-10-20', dict(gastos=[('2026-10-18', 100000, 'otros')])),
    ('G_cero_dia_20', '2026-10-20', dict()),
    ('q1_negativo_G_0', '2026-10-20', dict(a1=300000, salary=1450000)),
    ('q1_negativo_con_G', '2026-10-20', dict(a1=300000, salary=1450000, gastos=[('2026-10-18', 900000, 'otros')])),
    ('deuda_vence_el_20_con_G', '2026-10-24', dict(salary=1300000, a1=650000, debts=[('d1', 'Tarjeta', 'card', 500000, 36, 150000, 20)], gastos=[('2026-10-22', 120000, 'otros')])),
    ('pago_el_15_hoy_20', '2026-10-20', dict(payday=15, salary=1300000, a1=650000, gastos=[('2026-10-10', 200000, 'otros'), ('2026-10-17', 300000, 'otros')])),
    ('pago_el_24_hoy_20_gasto_del_mes_pasado', '2026-10-20', dict(payday=24, salary=1300000, a1=650000, gastos=[('2026-09-26', 350000, 'otros')])),
    ('dia_15_igual_que_antes', '2026-10-15', dict(salary=1300000, a1=650000, gastos=[('2026-10-10', 300000, 'otros')])),
    ('dia_10_no_alcanza_igual_que_antes', '2026-10-10', dict(salary=1300000, a1=500000, gastos=[('2026-10-05', 250000, 'otros')])),
]
PONER = r"""(c)=>{closeSheet(true);S.salary=c.salary;S.essentials=c.essentials;S.payday=c.payday;S.payments=[];S.fund={balance:0,monthly:0};S.yearly=[];
  S.debts=c.debts.map(([id,name,type,balance,apr,min,due])=>({id,onb:false,name,type,balance,apr,min,due,ins:0}));S.budget=S.debts.reduce((a,d)=>a+d.min,0);
  S.pro={on:false,g:c.gastos.map(([d,a,k],i)=>({id:'f'+i,d,a,k,g:k==='otros'?'q':'b',m:'',src:'mano'})),q:{on:true,a:c.a1}};save();tab='savings';render(true);
  const Q=proQuin(),n=s=>s==null?null:String(s).replace(/\s+/g,' ').trim(),tx=q=>{const e=document.querySelector(q);return e?n(e.textContent):null;};
  return {free:freeCash(),G:bgState().G,left:leftNow(),q1:Q&&Q.q1,q2:Q&&Q.q2,q1p:Q&&Q.q1p,q2p:Q&&Q.q2p,move:Q&&Q.move,short:Q&&Q.short,
    primera:tx('#pfQ1 .num'),segunda:tx('#pfQ2 .num'),frase:tx('#pfQPh'),arriba:tx('#moneyCard .eyebrow')+' '+tx('#moneyCard .big')};}"""


async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        for nombre, dia, cambios in CASOS:
            c = {**BASE, **cambios}
            ctx, pg, errs = await nueva(390, 844, est=estado([deuda('a', 'A', 'card', 1000, 100, 5)], [], name='Ana', nameAsked=True), reloj=dia + 'T10:00:00-06:00')
            r = await pg.evaluate(PONER, c); r['errores'] = list(errs); out[nombre] = {'dia': dia, **r}
            await ctx.close()
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))

asyncio.run(main())
