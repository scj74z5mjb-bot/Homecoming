# Ronda 5: abre un estado guardado (de nombres.py o centimos_azar.py) y muestra lo que ve la persona: Hoy, Tu plan, ¿Y si…?, paso 4, paso 5, «Me cayó plata extra».
# Uso: CHROME=... APP=... ESTADO=archivo.json K=487 [CERO=1: las deudas con céntimos en ₡0] python3 ver_estado.py
import asyncio, os, sys, json, importlib.util
sys.argv = sys.argv[:1]; os.environ.setdefault('MODO', 'cero')
s = importlib.util.spec_from_file_location('ca', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'centimos_azar.py')); C = importlib.util.module_from_spec(s)
exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), C.__dict__)
K = int(os.environ['K']); X = next(x for x in json.load(open(os.environ['ESTADO'])) if x['k'] == K); c = X['est']
hoy = [dict(d) for d in c['hoy']]
if os.environ.get('CERO'): hoy = [dict(d, balance=0.0) if 0 < d['balance'] < 1 else d for d in hoy]
async def main():
    base, key = C.servir(C.APP)
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        o = await C.leer(b, base, key, C.estado(hoy, c, os.environ.get('IDIOMA', 'es')), c['monto'])
        print(json.dumps(dict(saldos={d['name']: (d['balance'], d['type'], d['apr']) for d in hoy}, pagos=[(p_['debt'], p_['date'], p_['total'], p_['extra']) for p_ in c['ps']], bud=c['bud'], met=c['met'], monto=c['monto'], **o), ensure_ascii=False, indent=1))
        await b.close()
asyncio.run(main())
