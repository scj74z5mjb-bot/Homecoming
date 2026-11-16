"""Sonda de Revisión (vuelta C1, no es del repo): el .ics de una compra a cuotas con adelanto de la cuota del mes que viene, en estados que el barrido de 120
no tenía: saldo que no es múltiplo de la cuota (un extra de antes) y cuota con céntimos (₡33,333.33, noviembre pagado con ₡33,334 como pide la fila, 6bh.3).
También el día 1 del mes adelantado (el adelanto con fecha del 11 nov). Modelo propio (sin el código de la app):
  el mes adelantado debe máx(0, c − lo adelantado), al céntimo; lo que queda después se cobra de a c por mes (la última, lo que sobre).
  Los avisos esperados son los meses que deben algo (más de ₡0.005), empezando por el mes adelantado.
Junto al modelo se guarda lo que la app dice ese mismo día: «termina en» (cuoEndOf) y la fila del mes en curso. python3 barrido_c1x.py <carpeta app>"""
import asyncio, os, sys, json
P = '/tmp/claude-0/wn3/pruebas/v7114'
sys.path.insert(0, os.path.join(P, 'p006')); sys.path.insert(0, P)
from _p006 import *  # noqa
import k2a_f1 as K
sys.path.insert(0, '/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/c1')
import ics_propio
K.leer_ics = ics_propio.leer_ics


def ym_add(y, m, k):  # m 1..12
    t = y * 12 + (m - 1) + k
    return f'{t // 12}-{t % 12 + 1:02d}'


def r2(x):
    return round(x + 1e-9, 2)


FAM = {
    # nombre: (c, cuota de noviembre pagada, extras de antes que bajan el saldo, adelantos (cada uno una lista de pagos con el mes que viene))
    'irreg': (20000, 20000, (5000, 10000, 15000), ((5000,), (10000,), (15000,), (19999,), (20000,), (25000,), (40000,), (10000, 10000), (10000, 5000))),
    'cen': (33333.33, 33334, (0, 0.67, 1.34, 5000), ((33333,), (33333.33,), (33334,), (16666.67, 16666.66), (16667, 16667), (10000,), (40000,))),
}


def casos_para(hoy):
    y, m, d = map(int, hoy.split('-'))
    dia1 = d == 1          # el día 1 del mes adelantado: el adelanto se hizo el 11 del mes anterior
    if dia1:
        y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    nxt = ym_add(y, m, 1)
    cur = f'{y}-{m:02d}'
    out = []
    for fam, (c, nov, extras, adel) in FAM.items():
        for due in (1, 5, 10, 28, 31):
            for k in (2, 3, 6):          # cuotas que faltaban contando la de este mes
                for x in extras:
                    Bpre = r2((k - 1) * c - x)          # después de la cuota de este mes y de un extra de antes
                    if Bpre <= 0.005:
                        continue
                    for A in adel:
                        a = r2(sum(A))
                        if a > Bpre + 0.005:
                            continue                  # la app no deja anotar más que el saldo
                        B = r2(Bpre - a)
                        if B <= 0.005:
                            continue                  # la deuda queda en cero: no hay aviso
                        deb = dict(K.cuo('t', 'Tele', k, c, due), balance=B)
                        pagos = [pago_mes('n1', 't', f'{cur}-05', nov)] + [pago_mes(f'a{j}', 't', f'{cur}-11', v, mes=nxt) for j, v in enumerate(A)]
                        debe, rest = [], B
                        dic = r2(c - a) if a < c - 0.005 else 0
                        dic = min(dic, rest)
                        if dic > 0.005:
                            debe.append(nxt); rest = r2(rest - dic)
                        j = 2
                        while rest > 0.005:
                            debe.append(ym_add(y, m, j)); rest = r2(rest - c); j += 1
                        out.append({'id': f'{fam}|d{due}|k{k}|x{x}|a{"+".join(str(v) for v in A)}', 'fam': fam, 'regular': x == 0 and fam == 'irreg',
                                    'debt': deb, 'pagos': pagos, 'esperado': debe, 'a_medias': a < c - 0.005})
    return out


def caso_fecha(hoy):
    async def f(nueva):
        R = {'info_n': 0, 'info_malos': []}
        C = casos_para(hoy)
        ctx, pg, errs = await abrir(nueva, K.base('es'), hoy)
        try:
            for x in C:
                e = est([x['debt']], x['pagos'], payday=10)
                got = await pg.evaluate("""(e)=>{S=Object.assign(S,JSON.parse(JSON.stringify(e)));const ics=remindersICS();const d=S.debts[0],mp=monthPayments(),k=cuoEndOf(d,mp),r=mp.find(z=>z.d.id==='t')||{};
                    return {ics, termina:Math.floor(k/12)+'-'+String(k%12+1).padStart(2,'0'), cuoLeft:cuoLeft(d), fila:{amount:r.amount,pagada:!!r.paid}}}""", e)
                cal = K.leer_ics(got['ics'], 't')
                meses = cal['meses'] if cal else []
                R['info_n'] += 1
                x['app'] = meses; x['termina'] = got['termina']; x['fila'] = got['fila']; x['cuoLeft'] = got['cuoLeft']
                if meses != x['esperado']:
                    R['info_malos'].append({'id': x['id'], 'app': meses, 'modelo': x['esperado'], 'termina_pantalla': got['termina'], 'faltan': got['cuoLeft'], 'fila_hoy': got['fila']})
            R['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        grupos = {}
        for x in C:
            g = (x['fam'], 'a_medias' if x['a_medias'] else 'entera_o_de_mas')
            t = grupos.setdefault('|'.join(g), [0, 0, 0])
            t[0] += 1
            if x['app'] != x['esperado']:
                t[1] += 1
            if x['app'] and x['app'][-1] != x['termina']:
                t[2] += 1
        R['info_grupos_total_malos_fin_distinto_de_termina'] = grupos
        return R
    return f


CASOS = [(f'f_{h}', caso_fecha(h)) for h in ('2026-11-11', '2026-11-30', '2026-12-01', '2026-12-30')]

def control_mes_en_curso():
    """De antes del adelanto (no es C1): el mes en curso a medias, sin adelanto, con saldo que no es múltiplo de la cuota.
    Tele c=20,000; antes de noviembre debía 95,000 (nov, dic, ene, feb de 20,000 y mar de 15,000); en noviembre pagó 15,000 (le faltan 5,000)."""
    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, K.base('es'), '2026-11-11')
        try:
            for nombre, pag in (('nov_15000_de_20000', 15000), ('nov_10000_de_20000', 10000)):
                e = est([dict(K.cuo('t', 'Tele', 5, 20000, 20), balance=95000 - pag)], [pago_mes('n1', 't', '2026-11-05', pag)], payday=10)
                got = await pg.evaluate("""(e)=>{S=Object.assign(S,JSON.parse(JSON.stringify(e)));const ics=remindersICS();const d=S.debts[0],mp=monthPayments(),k=cuoEndOf(d,mp),r=mp.find(z=>z.d.id==='t')||{};
                    return {ics, termina:Math.floor(k/12)+'-'+String(k%12+1).padStart(2,'0'), cuoLeft:cuoLeft(d), fila:{amount:r.amount,pagada:!!r.paid}}}""", e)
                cal = K.leer_ics(got['ics'], 't')
                R['info_' + nombre] = {'cal': cal, 'termina': got['termina'], 'faltan': got['cuoLeft'], 'fila': got['fila'],
                                       'modelo': ['2026-11', '2026-12', '2027-01', '2027-02', '2027-03']}
            R['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        return R
    return f


CASOS.append(('control_mes_en_curso_de_antes', control_mes_en_curso()))

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'barrido_c1x'))
