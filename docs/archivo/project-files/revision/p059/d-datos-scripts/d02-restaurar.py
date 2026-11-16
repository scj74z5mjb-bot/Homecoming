# d02 · restaurar archivos de respaldo armados a mano (spec 6u.2 B1/B3, 6q.2 R1/R4/R14/R16, 6ac, regla 6). Reloj fijo 28 oct 2026.
import sys, os, json, tempfile, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _d import *
sys.path.insert(0, os.path.join(W, 'pruebas', 'v789'))
from _e789 import restaurar, abrir_ajustes, esperar, cerrar_recorrido, tu_plata
TRAMPA = '<img src=x onerror="window.__X=(window.__X||0)+1">'
def g(i, d, a, k, m='', src='mano'): return {'id': i, 'd': d, 'a': a, 'k': k, 'g': 'b', 'm': m, 'src': src}
BUEN = grp_de(MAQUETA_A)
def gr(**over):
    x = json.loads(json.dumps(BUEN)); 
    for i, kv in over.items():
        x[int(i[1:])].update(kv)
    return x
CASOS = {
 'ids_repetidos': [dict(BUEN[0]), dict(BUEN[0]), BUEN[2], BUEN[3], BUEN[4]],
 'seis_grupos': BUEN + [{'id': 'gustos', 'n': 'x', 'a': 1, 'c': 'verde'}],
 'monto_negativo': gr(g0={'a': -5}),
 'monto_decimal': gr(g0={'a': 300000.5}),
 'monto_string': gr(g0={'a': '300000'}),
 'color_que_no_existe': gr(g0={'c': 'rojo'}),
 'nombre_html': gr(g0={'n': TRAMPA}, g1={'n': '&lt;b&gt;x&amp;'}, g2={'n': '​​⁠'}, g3={'n': 'a"b\'c'}),
 'emoji_malo': gr(g0={'e': TRAMPA}, g1={'e': 'ab'}, g2={'e': '🦜🦜'}, g3={'e': 5}, g4={'e': {'x': 1}}),
 'emoji_bueno': gr(g4={'e': '🦜'}),
 'version_futura': [dict(x, futuro={'z': 1}, v=99) for x in BUEN],
}
GASTOS = [
 g('a1', '2026-02-30', 1000, 'casa'), g('a2', '2027-01-01', 2000, 'comida'), g('a3', '2025-10-30', 3000, 'otros'),
 g('a4', '2026-10-27', 10**12, 'casa'), g('a5', '2026-10-27', 999999999999, 'gustos'), g('a6', '2026-10-27', 5000, 'xxx'),
 g('a7', '2026-10-27', 7000, 'com'), g('a8', '2026-10-27', 8000, 'otros', src='raro'), g('a9', '2026-10-27', 9000, 'otros', m=TRAMPA),
 g('a10', '2026-10-27', 1000, 'otros', m='X' * 10000), g('dup', '2026-10-26', 1111, 'otros', m='PRIMERO'), g('dup', '2026-10-26', 2222, 'otros', m='SEGUNDO'),
 g('a11', '2026-10-27', 1.5, 'casa'), g('a12', '2026-10-27', '500', 'casa'), g('a13', '2026-10-27', -500, 'otros'),
 g('a14', '2026-10-28T10:00', 500, 'otros'), g('a15', '2026-10-29', 600, 'otros'), {'__proto__': 1, 'id': 'p', 'd': '2026-10-27', 'a': 1, 'k': 'otros', 'src': 'mano'},
]
async def estado_app(pg):
    return await pg.evaluate("""(k)=>{const B=bgState();return {ok:B.ok,M:B.M,Sg:B.Sg,O:B.O,G:B.G,X:B.X,grp:(S.pro&&S.pro.grp)||null,
      ng:(S.pro&&S.pro.g||[]).length,ids:(S.pro&&S.pro.g||[]).map(x=>x.id),X_html:window.__X||0,img:document.querySelectorAll('img[src="x"]').length,
      toast:(document.querySelector('.toast,#toast')||{}).innerText||''}}""", KEY_POR_DEFECTO)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        base = est_base(grp=grp_de(MAQUETA_A))
        for nom, grp in (CASOS.items() if not os.environ.get('SIN_GRP') else []):
            ctx, pg, errs = await nueva(est=base)
            arch = json.loads(json.dumps(base)); arch['pro']['grp'] = grp; arch['pro']['g'] = [g('b1', '2026-10-27', 4000, 'gustos', m='SODA')]
            c = await restaurar(pg, arch)
            await tu_plata(pg)
            # abrir la hoja del grupo, la de colores y «Cuánto va a cada grupo» para ver si algo se pinta como HTML
            vis = await pg.evaluate("()=>{const c=document.querySelector('#bgCard');return c?c.innerText.replace(/\\s+/g,' ').slice(0,400):null}")
            if await pg.locator('#bgEdit').count():
                await pg.locator('#bgEdit').scroll_into_view_if_needed(); await pg.click('#bgEdit'); await esperar(pg, 600)
            r = await estado_app(pg)
            out(caso=nom, confirmo=c, ok=r['ok'], grp=[(x.get('id'), x.get('n'), x.get('a'), x.get('c'), x.get('e')) for x in (r['grp'] or [])], html_ejecutado=r['X_html'], img=r['img'], tarjeta=vis, errores=errs)
            await ctx.close()
        # gastos raros
        ctx, pg, errs = await nueva(est=base)
        arch = json.loads(json.dumps(base)); arch['pro']['g'] = GASTOS; arch['version'] = 999; arch['futuro'] = {'x': [1, 2]}
        c = await restaurar(pg, arch)
        r = await estado_app(pg)
        out(caso='gastos_raros', confirmo=c, ids_que_entraron=r['ids'], G=r['G'], Sg=r['Sg'], O=r['O'], X=r['X'], html=r['X_html'], errores=errs)
        await tu_plata(pg)
        money = await pg.evaluate("()=>[...document.querySelectorAll('#bgCard .big,#moneyCard .big')].map(e=>e.innerText)")
        # abrir la lista de Otros y la de todo
        for sel in ['#bgOther', '#bgAll']:
            if await pg.locator(sel).count():
                await pg.locator(sel).scroll_into_view_if_needed(); await pg.click(sel); await esperar(pg, 600)
                filas = await pg.evaluate("()=>[...document.querySelectorAll('#sheet [data-action=pf-g]')].map(b=>[b.dataset.id,b.innerText.replace(/\\s+/g,' ').slice(0,80)])")
                out(caso='lista ' + sel, filas=filas, html=await pg.evaluate("()=>window.__X||0"), anchopag=await pg.evaluate("()=>[document.documentElement.scrollWidth,innerWidth]"))
                # tocar la fila del segundo «dup» y quitarlo
                dups = await pg.locator('#sheet [data-action=pf-g][data-id=dup]').count()
                if dups >= 2:
                    await pg.locator('#sheet [data-action=pf-g][data-id=dup]').nth(1).click(); await esperar(pg, 600)
                    titulo = await pg.evaluate("()=>{const h=document.querySelector('#sheet h3');return h?h.innerText:''}")
                    await pg.click('#sheet [data-action=pf-rm]'); await esperar(pg, 500)
                    q = await pg.evaluate("()=>{const e=document.querySelector('#confirm, .confirm, #ask');return document.body.innerText.match(/¿Quitar[^?]*\\?/)?.[0]||''}")
                    await pg.click('#confirmYes'); await esperar(pg, 700)
                    quedan = await pg.evaluate("()=>S.pro.g.filter(x=>x.id==='dup').map(x=>x.m+':'+x.a)")
                    out(caso='quitar el SEGUNDO de dos con el mismo id', toque='fila 2 (SEGUNDO ₡2,222)', hoja_abierta=titulo, pregunta=q, quedan_con_id_dup=quedan)
                break
        out(caso='montos en pantalla', montos=money, errores=errs)
        # restaurar dos veces el mismo archivo
        await pg.evaluate('()=>{try{closeSheet(true)}catch(_){}}'); await esperar(pg, 400)
        c2 = await restaurar(pg, arch); n1 = (await estado_app(pg))['ng']
        c3 = await restaurar(pg, arch); n2 = (await estado_app(pg))['ng']
        out(caso='restaurar dos veces', despues_1=n1, despues_2=n2, errores=errs)
        await ctx.close()
        # miles de gastos
        for N in (5000, 50000):
            ctx, pg, errs = await nueva(est=base)
            arch = json.loads(json.dumps(base)); arch['pro']['g'] = [g('m%d' % i, '2026-10-%02d' % (24 + i % 5), 100 + i, ['casa', 'comida', 'otros', 'gustos'][i % 4], m='TIENDA %d' % (i % 50)) for i in range(N)]
            t0 = time.time(); c = await restaurar(pg, arch); t1 = time.time()
            t2 = time.time(); await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 300); t3 = time.time()
            rt = await pg.evaluate("()=>{const t=performance.now();render(true);return performance.now()-t}")
            lt = None
            if await pg.locator('#bgOther').count():
                t4 = time.time(); await pg.locator('#bgOther').scroll_into_view_if_needed(); await pg.click('#bgOther'); await esperar(pg, 300); lt = round(time.time() - t4, 2)
            # pegar con miles de gastos: proLastK recorre la lista
            pt = await pg.evaluate("()=>{const t=performance.now();for(let i=0;i<20;i++)proLastK('NO EXISTE');return (performance.now()-t)/20}")
            out(caso='miles de gastos', N=N, restaurar_s=round(t1 - t0, 2), tu_plata_s=round(t3 - t2, 2), render_ms=round(rt), lista_otros_s=lt, proLastK_ms=round(pt, 1), ng=(await estado_app(pg))['ng'], errores=errs[:3])
            await ctx.close()
        await b.close()
asyncio.run(main())
