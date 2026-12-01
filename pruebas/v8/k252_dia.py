"""K252 (H1 de K248), medida para la directora: ¿«Terminás» cambia entre el día antes del adelanto y el día del adelanto? Caso de Revisión 2:
préstamo al 24 %, cuota ₡20,000; el 2 nov pagó la cuota de noviembre (saldo ₡15,700); el 9 nov adelantó ₡5,000 de la de diciembre (saldo ₡10,700).
Lee planEndQ (meses de «Terminás») y wizMins con varios pagos al mes, el 8 nov (antes) y el 9 nov (el día), con la app tal cual y con
window.__k248h=false (sin el arreglo). Solo mide; no usa assert."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7116'))
import _c116 as C  # noqa: E402
APP = os.environ.get('APPDIR')
L = """(bs)=>{const out={mins:Math.round(S.debts.reduce((t,d)=>t+dueMin(d),0)),bal:S.debts[0].balance,filas:[]};
 for(const b of bs){const P=simulate(S.debts,b,S.method),mp=monthPayments(S.debts,b,S.method),f=()=>{const e=planEndQ(S.debts,b,S.method,P,mp);return isFinite(e.m)?[e.m,e.sh||0,calN(e.m,e.sh)]:'Infinity'};
  const k=window.__k248h;window.__k248h=false;let a;try{a=f()}finally{window.__k248h=k}out.filas.push({b,sim_ok:P.ok,sin_arreglo:a,con_arreglo:f()});}return out}"""
def est(dia):
    ds = [C.deuda('p', 'Préstamo', 'loan', 15700.0 if dia == 'antes' else 10700.0, 20000.0, 15, apr=24)]
    ps = [C.pago('n1', 'p', '2026-11-02', 20000.0, interest=700.0)]
    if dia != 'antes':
        ps.append(C.pago('a1', 'p', '2026-11-09', 5000.0, interest=0, mes='2026-12'))
    e = C.estado(ds, ps, budget=20000); e['startAt'] = '2026-10-01'; return e
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for dia, reloj in (('antes', '2026-11-08T10:00:00-06:00'), ('dia', '2026-11-09T18:00:00-06:00'), ('despues', '2026-11-13T10:00:00-06:00')):
            ctx, pg, errs = await C.abrir(b, est(dia), reloj=reloj, carpeta=APP, fijo=True)
            r = await pg.evaluate(L, [10914, 12000, 15000, 16014, 20000, 25000])
            print(dia, json.dumps(r, ensure_ascii=False), errs[:2], flush=True)
            await ctx.close()
        await b.close()
asyncio.run(main())
