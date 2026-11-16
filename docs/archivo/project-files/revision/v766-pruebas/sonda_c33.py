# Sonda del revisor (20 oct): C33, ¿cuándo `extraTarget()||targetDebt()` (lo que escribe C33) es distinto de lo que elige shExtra (`...||live.find(liveName)||live[0]`, :2487)?
import asyncio, os, sys, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pruebas'))
src = open('k2k5_horas_hoja.py', encoding='utf8').read().replace('asyncio.run(main())', '')
G = {'__file__': os.path.abspath('k2k5_horas_hoja.py'), '__name__': 'k25'}; exec(compile(src, 'k2k5', 'exec'), G)
CASOS = {
 'una deuda con ₡0,40 y su pago del mes': dict(debts=[dict(id='d1', name='Visa', type='card', balance=0.4, apr=36, min=20000, due=5, ins=0)],
     payments=[dict(id='p1', debt='d1', date='2026-10-05', total=20000, interest=0, ins=0, extra=False)], budget=20000),
 'solo una compra a cuotas': dict(debts=[dict(id='d1', name='Tienda', type='cuotas', balance=60000, apr=0, min=10000, due=5, ins=0)], payments=[], budget=10000),
 'cuotas y una con ₡0,40': dict(debts=[dict(id='d1', name='Tienda', type='cuotas', balance=60000, apr=0, min=10000, due=5, ins=0), dict(id='d2', name='Visa', type='card', balance=0.4, apr=36, min=20000, due=5, ins=0)],
     payments=[dict(id='p1', debt='d2', date='2026-10-05', total=20000, interest=0, ins=0, extra=False)], budget=30000),
 'Visa y Banco (el de la revisión)': dict(debts=[dict(id='d1', name='Visa', type='card', balance=30000, apr=24, min=5000, due=5, ins=0), dict(id='d2', name='Banco', type='loan', balance=500000, apr=24, min=20000, due=15, ins=0)], payments=[], budget=60000),
}
async def m():
    async with G['async_playwright']() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k, c in CASOS.items():
            ctx, pg = await G['abrir'](b, G['estado'](aguinaldo=650000, aguiYear=2026, **c))
            o = await pg.evaluate("""()=>{const live=S.debts.filter(d=>d.balance>.005),e=extraTarget(),t=targetDebt(),c33=e||t,sh=e||t||live.find(liveName)||live[0];
              return {extraTarget:e&&e.name,targetDebt:t&&t.name,c33:c33?c33.name:null,shExtra:sh?sh.name:null,frase:aguiPlanText().replace(/<[^>]+>/g,'').slice(0,110)}}""")
            print(k, '→', json.dumps(o, ensure_ascii=False)); await ctx.close()
        await b.close()
asyncio.run(m())
