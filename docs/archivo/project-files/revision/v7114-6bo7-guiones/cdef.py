"""Casos a mano de Revisión para 6bo.7 regla 10 c, d, e y f, por la pantalla. Uso: python3 cdef.py <app> [<app2> ...]"""
import asyncio, json, sys
exec(open('<trabajo>/p6/adel.py').read().split('DIAS = [')[0])
src = open('<trabajo>/p6/adel.py').read()
exec(src[src.index('FIG = '):src.index('async def trabajador')])

CAMPO = "()=>{const e=document.getElementById('pDate');return e?[e.min,e.max,e.value]:null}"
PAGOS = "()=>S.payments.map(p=>({id:p.id,debt:p.debt,date:p.date,total:p.total,mes:p.mes,extra:!!p.extra,pre:!!p.pre,all:p.all}))"

async def abrir_fila(pg, k):
    await cerrar(pg)
    await pg.evaluate("()=>shYp()"); await pg.wait_for_timeout(150)
    await pg.click(f'#sheet .mp-pick[data-k="{k}"]'); await pg.wait_for_timeout(80)
    await pg.click('#mpPay'); await pg.wait_for_timeout(150)

async def poner_fecha(pg, v):
    await pg.evaluate("(v)=>{const i=document.getElementById('pDate');i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}))}", v)
    await pg.wait_for_timeout(60)

async def correr(app):
    base = servir(app); R = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.clock.install(time='2026-10-30T10:00:00-06:00')
        # Tarjeta A vence el 31 (fila de octubre dentro de la ventana), Préstamo B el 20 (fila de noviembre), octubre de B ya pagado
        d = [deuda('a', 'Tarjeta A', 'card', 400000, 20000, 31, apr=36), deuda('b', 'Préstamo B', 'loan', 900000, 45000, 20, apr=24, ins=3500)]
        e0 = estado(d, [pago('o1', 'b', '2026-10-20', 48500, interest=18000, ins=3500)], payday=30, budget=100000)
        # c: fila de este mes desde la hoja de «¿Ya pagaste?»
        await cargar(pg, base, '2026-10-30', e0)
        await abrir_fila(pg, '2026-10:a')
        R['c_campo_fila_de_este_mes'] = await pg.evaluate(CAMPO)
        await poner_fecha(pg, '2026-09-28')
        await confirmar(pg)
        R['c_d_pago_con_fecha_de_septiembre'] = [x for x in await pg.evaluate(PAGOS) if x['debt'] == 'a']
        # lo mismo desde «Pagos de este mes» (la hoja de siempre): sin min
        await cargar(pg, base, '2026-10-30', e0)
        await cerrar(pg); await pg.evaluate("()=>shMonth()"); await pg.wait_for_timeout(150)
        await pg.click('#sheet .mp-row[data-id="a"] .mp-pick'); await pg.wait_for_timeout(80)
        await pg.click('#mpPay'); await pg.wait_for_timeout(150)
        R['c_campo_hoja_de_siempre'] = await pg.evaluate(CAMPO)
        # d: adelanto con fecha fuera del rango
        e1 = estado(d, [pago('o1', 'b', '2026-10-20', 48500, interest=18000, ins=3500), pago('o2', 'a', '2026-10-15', 20000, interest=12000)], payday=30, budget=100000)
        await cargar(pg, base, '2026-10-30', e1)
        await abrir_fila(pg, '2026-11:b')
        R['d_campo_adelanto'] = await pg.evaluate(CAMPO)
        await poner_fecha(pg, '2026-09-15')
        await confirmar(pg)
        R['d_adelanto_con_15_sep'] = [x for x in await pg.evaluate(PAGOS) if x['id'] not in ('o1', 'o2')]
        # e: adelanto a medias: «¿Pagaste todo?» con el monto de la fila
        await cargar(pg, base, '2026-10-30', e1)
        await abrir_fila(pg, '2026-11:b')
        fila = await pg.evaluate("()=>{const b=document.querySelector('#sheet [data-action=pay-confirm]');return b?b.dataset.mes:null}")
        await pg.evaluate("()=>{const i=document.getElementById('pTotal');i.value='30000';i.dispatchEvent(new Event('input',{bubbles:true}))}")
        await pg.click('#sheet [data-action=pay-confirm]'); await pg.wait_for_timeout(250)
        R['e_pregunta'] = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?s.innerText.replace(/\\s+/g,' ').slice(0,300):null}")
        await cerrar(pg)
        await pg.evaluate("()=>shYp()"); await pg.wait_for_timeout(150)
        R['e_fila_en_la_hoja'] = await pg.evaluate("()=>{const r=document.querySelector('#sheet .mp-row[data-k=\"2026-11:b\"]');return r?r.innerText.replace(/\\s+/g,' '):null}")
        # f: archivo con mes en un pago extra, en uno pre y en uno normal
        e2 = estado(d, [pago('o1', 'b', '2026-10-20', 48500, interest=18000, ins=3500), pago('o2', 'a', '2026-10-15', 20000, interest=12000),
                        pago('x1', 'a', '2026-10-30', 5000, extra=True, mes='2026-11'), pago('pr', 'onb0', '2026-10-05', 9000, pre=1, mes='2026-11', name='V'),
                        pago('n1', 'b', '2026-10-30', 45000, interest=17000, ins=3500, mes='2026-11'), pago('n2', 'b', '2026-10-30', 1, interest=0, mes='2026-12')], payday=30, budget=100000)
        await cargar(pg, base, '2026-10-30', e2)
        R['f_al_cargar'] = await pg.evaluate(PAGOS)
        R['f_guardado'] = await pg.evaluate("(k)=>JSON.parse(localStorage.getItem(k)).payments.map(p=>[p.id,p.mes||null])", KEY)
        R['err'] = errs
        await br.close()
    return R

for a in sys.argv[1:]:
    print('==', a)
    print(json.dumps(asyncio.run(correr(a)), ensure_ascii=False, indent=1))
