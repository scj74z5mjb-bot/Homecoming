"""(a) La rama 6by.2 punto por punto, con las hojas de la app. Cada escenario: estado, pasos (pagar/extra), y después de cada paso
«Terminás» (m), el final del mes 1 de la deuda N2 (F.bal), su interés (F.ii) y F.int; al final, lo que dice modelo.py (rev761) y una cuenta
escrita aquí desde 6by.2 (b0 + pi + pf con pi sobre la base F1 SIN plata extra, como dice 8e.9/F1). Uso: APP=116|115 python3 sondas_a.py [esc,...]"""
import asyncio, json, os, sys
from decimal import Decimal as D, ROUND_HALF_UP
import h
from playwright.async_api import async_playwright

APP = {'116': h.APP116, '115': h.APP115}.get(os.environ.get('APP', '116')) or os.path.abspath(os.environ['APP'])
SOLO = [x for x in (sys.argv[1].split(',') if len(sys.argv) > 1 else []) if x]
dd = h.deuda


def c2(x):
    return D(str(x)).quantize(D('0.01'), rounding=ROUND_HALF_UP)


def mio(st, did, ym='2026-10'):
    """6by.2 escrito desde el texto: fila pagada (se lee de la app), N2 este mes = capital de los pagos normales <= 0.005, b0 > 0.005,
    pi = interés de la base F1 (saldo de hoy + capital de los pagos NORMALES, F1) en céntimos − anotado, >= 0; pf = póliza − anotada (sin pagos normales: la póliza)."""
    d = next(x for x in st['debts'] if x['id'] == did)
    reg = [p for p in st['payments'] if p['debt'] == did and not p.get('extra') and (p.get('mes') or p['date'][:7]) == ym]
    cap = lambda p: max(D(0), D(str(p['total'])) - D(str(p.get('interest') or 0)) - D(str(p.get('ins') or 0)))
    b0 = D(str(d['balance']))
    F1 = b0 + sum((cap(p) for p in reg), D(0))
    rec = c2(sum((D(str(p.get('interest') or 0)) for p in reg), D(0)))
    pi = max(D(0), c2(F1 * D(str(d['apr'])) / 1200) - rec)
    ri = sum((D(str(p.get('ins') or 0)) for p in reg), D(0))
    pf = max(D(0), D(str(d.get('ins', 0))) - ri) if ri > 0 else D(str(d.get('ins', 0)))
    n2 = sum((cap(p) for p in reg), D(0)) <= D('0.005')
    act = bool(reg) and n2 and b0 > D('0.005') and pi + pf >= 1
    return dict(fin=float(c2(b0 + pi + pf)) if act else float(b0), act=act, pi=float(pi), pf=float(pf), F1=float(F1), rec=float(rec))


ESC = {
    # 8e.5: el interés anotado queda MAYOR que el de la base F1 porque después del pago normal entra plata extra a la misma deuda
    's1_extra_despues': dict(ds=[dd('d0', 'Préstamo Rojo', 'loan', 607000, 36, 18000, 1500), dd('d1', 'Banco Azul', 'card', 76000, 24, 5000)], bud=23000, met='snowball',
                             pasos=[('pagar', 'd1', 5000, {}), ('pagar', 'd0', 18000, {}), ('extra', 'd0', 100000)], n2='d0'),
    # lo mismo, con la póliza escrita en ₡0 (pf = 1,500 aunque pi = 0)
    's1b_extra_despues_nopf': dict(ds=[dd('d0', 'Préstamo Rojo', 'loan', 607000, 36, 18000, 1500), dd('d1', 'Banco Azul', 'card', 76000, 24, 5000)], bud=23000, met='snowball',
                                   pasos=[('pagar', 'd1', 5000, {}), ('pagar', 'd0', 18000, dict(interes=18000, poliza=0)), ('extra', 'd0', 100000)], n2='d0'),
    # plata extra ANTES del pago normal (la hoja calcula el interés sobre la base baja: deja de ser N2)
    's5_extra_antes': dict(ds=[dd('d0', 'Préstamo Rojo', 'loan', 607000, 36, 18000, 1500), dd('d1', 'Banco Azul', 'card', 76000, 24, 5000)], bud=23000, met='snowball',
                           pasos=[('pagar', 'd1', 5000, {}), ('extra', 'd0', 100000), ('pagar', 'd0', 18000, {})], n2='d0'),
    # céntimos en el saldo
    's2_centimos': dict(ds=[dd('d0', 'Banco Azul', 'card', 50000, 24, 5000), dd('n2', 'Tarjeta Roja', 'card', 616500.37, 36, 18000)], bud=30000, met='snowball',
                        pasos=[('pagar', 'd0', 12000, {}), ('pagar', 'n2', 18000, {})], n2='n2'),
    # tres pagos normales a la misma N2, todo interés
    's4_tres_pagos': dict(ds=[dd('d0', 'Banco Azul', 'card', 50000, 24, 5000), dd('n2', 'Tarjeta Roja', 'card', 616500, 36, 18000)], bud=30000, met='avalanche',
                          pasos=[('pagar', 'd0', 12000, {}), ('pagar', 'n2', 6000, {}), ('pagar', 'n2', 6000, {}), ('pagar', 'n2', 6000, {})], n2='n2'),
    # pago a medias MENOR que la póliza y después lo que falta (F3 entre los dos)
    's7_medias_bajo_poliza': dict(ds=[dd('d0', 'Préstamo Rojo', 'loan', 607000, 36, 18000, 1500), dd('d1', 'Banco Azul', 'card', 76000, 24, 5000)], bud=23000, met='snowball',
                                  pasos=[('pagar', 'd1', 5000, {}), ('pagar', 'd0', 1000, {}), ('fila', 'd0')], n2='d0'),
    # compra a cuotas con «Sí, era todo» por menos de la cuota (apr 0: nunca N2 con interés)
    's3_cuotas_era_todo': dict(ds=[dd('d0', 'Tele', 'cuotas', 120000, 0, 10000), dd('d1', 'Banco Azul', 'card', 76000, 24, 5000)], bud=15000, met='snowball',
                               pasos=[('pagar', 'd1', 5000, {}), ('pagar', 'd0', 4000, dict(era_todo=True))], n2='d0'),
    # «Sí, era todo» en un préstamo con póliza por menos que interés + póliza
    's9_era_todo_poliza': dict(ds=[dd('d0', 'Préstamo Rojo', 'loan', 400000, 36, 15000, 1500), dd('d1', 'Banco Azul', 'card', 900000, 12, 20000)], bud=60000, met='snowball',
                               pasos=[('pagar', 'd1', 20000, {}), ('pagar', 'd0', 12000, dict(era_todo=True))], n2='d0'),
    's4b_tres_pagos_bola': dict(ds=[dd('d0', 'Banco Azul', 'card', 50000, 24, 5000), dd('n2', 'Tarjeta Roja', 'card', 616500, 36, 18000)], bud=30000, met='snowball',
                          pasos=[('pagar', 'd0', 12000, {}), ('pagar', 'n2', 6000, {}), ('pagar', 'n2', 6000, {}), ('pagar', 'n2', 6000, {})], n2='n2'),
    's10_era_todo_poliza_n2': dict(ds=[dd('d0', 'Préstamo Rojo', 'loan', 700000, 36, 18000, 1500), dd('d1', 'Banco Azul', 'card', 900000, 12, 20000)], bud=50000, met='snowball',
                               pasos=[('pagar', 'd1', 20000, {}), ('pagar', 'd0', 18000, dict(era_todo=True))], n2='d0'),
    's10b_era_todo_no': dict(ds=[dd('d0', 'Préstamo Rojo', 'loan', 700000, 36, 18000, 1500), dd('d1', 'Banco Azul', 'card', 900000, 12, 20000)], bud=50000, met='snowball',
                               pasos=[('pagar', 'd1', 20000, {}), ('pagar', 'd0', 18000, dict(era_todo=False)), ('fila', 'd0')], n2='d0'),
    's13_adelanto_n2': dict(ds=[dd('d0', 'Banco Azul', 'card', 50000, 24, 5000), dd('n2', 'Tarjeta Roja', 'card', 616500, 36, 18000)], bud=30000, met='snowball',
                          pasos=[('pagar', 'd0', 12000, {}), ('pagar', 'n2', 18000, {}), ('adelanto', 'n2', 60000)], n2='n2'),
}


async def correr(b, nombre, e):
    st0 = h.estado(e['ds'], [], e['bud'], e['met'])
    ctx, pg = await h.abrir(b, APP, st0, '2026-10-14')
    out = dict(esc=nombre, app=os.path.basename(os.path.dirname(APP)) if APP.endswith('app') else APP, pasos=[])
    for p in e['pasos']:
        if p[0] == 'pagar':
            kw = dict(p[3])
            r = await h.pagar(pg, p[1], p[2], **kw)
            reg = dict(paso=f'pagar {p[1]} {p[2]} {kw}', anotado=h.N.anot(r, ('total', 'interest', 'ins')), pregunta=[v for v, _ in r['pregunta']])
        elif p[0] == 'extra':
            await h.extra(pg, p[1], p[2])
            reg = dict(paso=f'extra {p[1]} {p[2]}')
        elif p[0] == 'adelanto':   # «¿Ya pagaste?»: la fila de noviembre, con la hoja de la app (shPay con mes)
            n0 = await pg.evaluate("()=>S.payments.length")
            await pg.evaluate("([i,a])=>{closeSheet(true);shPay(i,a,'2026-11')}", [p[1], p[2]])
            await pg.wait_for_timeout(150)
            await pg.evaluate("()=>document.querySelector('#sheet.open [data-action=pay-confirm]').click()")
            await pg.wait_for_timeout(200)
            await pg.evaluate("()=>closeSheet(true)")
            nuevo = await pg.evaluate("n=>S.payments.slice(n).map(p=>({total:p.total,interest:p.interest,ins:p.ins,mes:p.mes||null,date:p.date}))", n0)
            reg = dict(paso=f'adelanto {p[1]} {p[2]}', anotado=nuevo)
        elif p[0] == 'fila':   # paga lo que falta de la fila, con lo que trae la hoja
            f = await h.fila(pg, p[1])
            falta = round(f['amount']) if f and not f['paid'] else 0
            r = await h.pagar(pg, p[1], falta) if falta > 0 else None
            reg = dict(paso=f'fila {p[1]} {falta}', anotado=h.N.anot(r, ('total', 'interest', 'ins')) if r else None)
        n = await pg.evaluate(h.NUMS)
        i = n['ids'].index(e['n2'])
        st = await h.guardado(pg)
        reg.update(m=n['m'], q=n['q'], fila=next((x for x in n['filas'] if x['id'] == e['n2']), None), saldo=n['saldo'][i],
                   F_bal=n['F']['bal'][i] if n['F'] else None, F_ii=n['F']['ii'][i] if n['F'] else None, F_int=n['F']['int'] if n['F'] else None,
                   F_fee=n['F']['fee'] if n['F'] else None, interes_plan=n['int'], mv=n['mv'], more=n['more'])
        try:
            mm = h.modelo_mes1(st)
            reg['modelo'] = dict(fin=mm['fin'][i] if mm['fin'] else None, m=mm['m'], interes=mm['interes'])
        except Exception as ex:
            reg['modelo'] = 'error ' + str(ex)[:120]
        reg['mio_6by2'] = mio(st, e['n2'])
        out['pasos'].append(reg)
    out['errores'] = pg.errs
    await ctx.close()
    return out


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k, e in ESC.items():
            if SOLO and k not in SOLO:
                continue
            try:
                o = await correr(b, k, e)
            except Exception as ex:
                o = dict(esc=k, excepcion=str(ex)[:300])
            print(json.dumps(o, ensure_ascii=False, default=str), flush=True)
        await b.close()

asyncio.run(main())
