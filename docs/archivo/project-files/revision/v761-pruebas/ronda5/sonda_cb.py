# Ronda 5: casos «cero-bola» de nombres.py. Para la deuda de «Lo de más va a», ¿lo que le falta después de su fila del mes (wiNeed) es 0? Y ¿la primera del recorrido de 17c con algo que falta es la que nombra ¿Y si…??
import asyncio, os, sys, json, importlib.util
sys.argv = sys.argv[:1]; os.environ.setdefault('MODO', 'cero')
s = importlib.util.spec_from_file_location('ca', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'centimos_azar.py')); C = importlib.util.module_from_spec(s)
exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), C.__dict__)
CASOS = []
for f in os.environ['ARCHS'].split(','):
    for c in json.load(open(f)):
        if any('¿Y si…? nombra primero' in x for x in c['fallas']): CASOS.append(c)
JS = """(va)=>{const pl={};monthPayments().forEach(x=>{pl[x.d.id]=x;});const need={};S.debts.forEach(d=>{need[d.name]=wiNeed(d,pl);});
 const ord=wiOrder().map(i=>S.debts[i]);const first=ord.find(d=>liveName(d)&&wiNeed(d,pl)>0);
 return {need_va:va.map(n=>need[n]),orden:ord.map(d=>d.name),primera:first?first.name:null,filas:monthPayments().map(x=>[x.d.name,x.amount,x.clears,!!x.paid])}}"""
async def main():
    base, key = C.servir(C.APP)
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for c in CASOS:
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page()
            await pg.clock.install(time=C.HOY + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
            st = C.estado(c['est']['hoy'], c['est'], c['lang'])
            await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(350)
            o = await pg.evaluate(JS, c['va']); await ctx.close()
            ysi1 = c['ysi'].split('.')[0]
            print(json.dumps(dict(k=c['k'], va=c['va'], ysi=ysi1, **o), ensure_ascii=False))
        await b.close()
asyncio.run(main())
