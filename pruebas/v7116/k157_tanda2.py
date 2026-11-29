"""K157 tanda 2 (spec 6v8.95, 6v8.96 y 6v8.97; votos de Wil del 29 nov): los textos se leen en la pantalla, letra por letra, en español y en inglés.
Los textos esperados están escritos aquí desde el spec (no salen del diccionario de la app), así que con la app de antes (aa4b3ba8) fallan.
La escribió quien construye, no un revisor.
  dcol_onb / dcol_propia · la hoja de color: «Color de tu total» solo con la deuda de la bienvenida sola (onbSolo); con una deuda tuya, como hoy;
  int_onb / int_propia   · la frase de la tasa supuesta en «¿Cuánto pago en intereses?»: «La tasa de tu total…» solo con onbSolo;
  wz2_una / wz2_una_nz / wz2_dos · el paso 2 de Armá tu plan con una deuda (con y sin «poné 0», con espacio duro) y, de control, con dos;
  mitad_*                · la frase de «Lo que debés, deuda por deuda» según el % de la fila (lrRound): 50,4 % y 49,6 % dicen «es la mitad»;
                           60 % «más de la mitad»; 40 % «La más grande…»; y al tocar un pedazo de la dona y soltarlo vuelve la misma frase.
Uso: APPDIR=<app> python3 v7116/k157_tanda2.py. Sale con 1 si algo falla.
"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa
NB = ' '
X = {
    'es': dict(dcol_onb='Color de tu total', dcol='Color de {d}', int_onb='La tasa de tu total la supusimos (20% al año). Con la real, los números cambian.',
               int_n='La tasa de {d} la supusimos (36.48% al año). Con la real, los números cambian.',
               wz_una='Así terminás antes. Si ahora no podés, poné' + NB + '0.', wz_una_nz='Así terminás antes.',
               wz_dos='Va a una sola deuda a la vez y terminás antes. Si ahora no podés, poné 0.',
               mitad='{d} es la mitad de lo que debés.', mas='{d} es más de la mitad de lo que debés.', grande='La más grande: {d}, con el 40% de lo que debés.'),
    'en': dict(dcol_onb='Color for your total', dcol='{d} color', int_onb='We assumed the rate for your total (20% a year). With the real one, the numbers change.',
               int_n='We assumed the rate for {d} (36.48% a year). With the real one, the numbers change.',
               wz_una='That way you finish sooner. If you can\'t right now, enter' + NB + '0.', wz_una_nz='That way you finish sooner.',
               wz_dos='It goes to one debt at a time, so you finish sooner. If you can\'t right now, enter 0.',
               mitad='{d} is half of what you owe.', mas='{d} is more than half of what you owe.', grande='The biggest: {d}, 40% of what you owe.'),
}
ONB = lambda bal=900000: C.deuda('o', 'Todas mis deudas', 'loan', bal, 40000, 15, apr=20, onb=True)  # noqa
def TJ(bal=300000, mn=15000, **k):
    k.setdefault('apr', 36)
    return C.deuda('a', 'Tarjeta Roja', 'card', bal, mn, 20, **k)


async def texto(pg, sel):
    return await pg.evaluate("(q)=>{const e=document.querySelector(q);return e?e.textContent.replace(/\\s+/g,' ').trim():null}", sel)


async def dcol(b, lang, ds, id):
    ctx, pg, errs = await C.abrir(b, C.estado(ds), lang=lang)
    await pg.evaluate("(i)=>shDCol(i)", id); await C.esperar(pg, 500)
    r = await pg.evaluate("()=>{const s=document.querySelector('#sheet.open');if(!s)return null;const h=s.querySelector('h3');const a=[...s.querySelectorAll('[aria-label]')].map(x=>x.getAttribute('aria-label'));return {h:h?h.textContent.trim():null,aria:a}}")
    await ctx.close(); return r, errs


async def intg(b, lang, ds):
    ctx, pg, errs = await C.abrir(b, C.estado(ds), lang=lang)
    await pg.evaluate("()=>shInt()"); await C.esperar(pg, 600)
    r = await texto(pg, '#sheet.open #intGuess'); await ctx.close(); return r, errs


async def paso2(b, lang, ds, budget):
    ctx, pg, errs = await C.abrir(b, C.estado(ds, budget=budget), lang=lang)
    await pg.evaluate("n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<6&&wiz&&wiz.step<n;k++){const s=wiz.step;wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}", 2)
    await C.esperar(pg, 500)
    st = await pg.evaluate("()=>wiz&&wiz.step")
    r = await pg.evaluate("()=>{const h=document.querySelector('.wiz h1.onb-q');const p=h&&h.nextElementSibling;return p?p.textContent:null}")
    await ctx.close(); return (st, r), errs


async def dona(b, lang, bals):
    ds = [C.deuda(k, n, 'card', v, 10000, 20, apr=30) for k, n, v in zip('pqr', ('Préstamo Uno', 'Tarjeta Dos', 'Tarjeta Tres'), bals)]
    ctx, pg, errs = await C.abrir(b, C.estado(ds), lang=lang)
    await pg.evaluate("()=>shTotal()"); await C.esperar(pg, 2600)
    a = await texto(pg, '#ringSay')
    await pg.evaluate("()=>{const h=document.querySelector('.ring-hit[data-k=\"1\"]');h.dispatchEvent(new MouseEvent('click',{bubbles:true}))}"); await C.esperar(pg, 400)
    tocado = await texto(pg, '#ringSay')
    await pg.evaluate("()=>{const h=document.querySelector('.ring-hit[data-k=\"1\"]');h.dispatchEvent(new MouseEvent('click',{bubbles:true}))}"); await C.esperar(pg, 400)
    suelto = await texto(pg, '#ringSay')
    filas = await pg.evaluate("()=>[...document.querySelectorAll('#sheet.open .row-btn .name small')].map(x=>x.textContent.split(' ')[0])")
    await ctx.close(); return (a, tocado, suelto, filas), errs


async def main():
    res = []
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for lang in ('es', 'en'):
            T = X[lang]
            def chk(nombre, ok, visto, errs):
                res.append({'caso': f'{nombre}_{lang}', 'ok': bool(ok) and not errs, 'visto': visto, 'errores': errs[:3]})
            r, e = await dcol(b, lang, [ONB()], 'o')
            chk('dcol_onb', r and r['h'] == T['dcol_onb'] and T['dcol_onb'] in r['aria'], r, e)
            r, e = await dcol(b, lang, [ONB(), TJ()], 'o')
            chk('dcol_propia_onb', r and r['h'] == T['dcol'].format(d='Faltan de anotar' if lang == 'es' else 'Still to write down'), r, e)  # con deudas tuyas se llama «Faltan de anotar» (6l Q), como hoy
            r, e = await dcol(b, lang, [ONB(), TJ()], 'a')
            chk('dcol_propia', r and r['h'] == T['dcol'].format(d='Tarjeta Roja'), r, e)
            r, e = await intg(b, lang, [ONB()])
            chk('int_onb', r == T['int_onb'], r, e)
            r, e = await intg(b, lang, [ONB(0), TJ(aprUnknown=True, apr=36.48)])
            chk('int_propia', r == T['int_n'].format(d='Tarjeta Roja'), r, e)
            (st, r), e = await paso2(b, lang, [TJ()], 15000)
            chk('wz2_una', st == 2 and r == T['wz_una'], [st, r], e)
            (st, r), e = await paso2(b, lang, [TJ(mn=0)], 0)
            chk('wz2_una_nz', st == 2 and r in (T['wz_una_nz'], T['wz_una']), [st, r, 'control: con mínimo 0 la app puede o no usar _nz; lo que no puede es decir el texto viejo'], e)
            (st, r), e = await paso2(b, lang, [TJ(), C.deuda('b', 'Banco Azul', 'card', 200000, 10000, 22, apr=30)], 25000)
            chk('wz2_dos', st == 2 and r == T['wz_dos'], [st, r], e)
            for nm, bals, esp in (('mitad_504', (504000, 496000), T['mitad'].format(d='Préstamo Uno')),
                                  ('mitad_496', (496000, 400000, 104000), T['mitad'].format(d='Préstamo Uno')),
                                  ('mas_60', (600000, 300000, 100000), T['mas'].format(d='Préstamo Uno')),
                                  ('grande_40', (400000, 350000, 250000), T['grande'].format(d='Préstamo Uno'))):
                (a, tocado, suelto, filas), e = await dona(b, lang, bals)
                chk(nm, a == esp and suelto == esp and tocado != esp, {'frase': a, 'tocado': tocado, 'suelto': suelto, 'filas': filas}, e)
        await b.close()
    for r in res:
        print(json.dumps(r, ensure_ascii=False))
    malos = [r['caso'] for r in res if not r['ok']]
    print(json.dumps({'resumen': 'v7116/k157_tanda2.py', 'casos': len(res), 'pasan': len(res) - len(malos), 'fallan': malos}, ensure_ascii=False))
    sys.exit(1 if malos else 0)

asyncio.run(main())
