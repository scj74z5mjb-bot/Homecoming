"""Sonda de Revisión: el .ics de una compra a cuotas con adelanto completo, a medias o de más, contra un modelo propio (sin el código de la app).
Modelo: saldo de hoy B (ya restados la cuota de este mes y el adelanto a). El mes siguiente debe max(0, c - a); los demás, c, hasta acabar B.
Los avisos esperados son los meses que deben algo. python3 barrido_cal.py <carpeta app>"""
import asyncio, os, sys, json, math
P = '<worktree>/pruebas/v7114'
sys.path.insert(0, os.path.join(P, 'p006')); sys.path.insert(0, P)
from _p006 import *  # noqa
import k2a_f1 as K

def ym_add(y, m, k):  # m 1..12
    t = y * 12 + (m - 1) + k
    return f'{t // 12}-{t % 12 + 1:02d}'

def casos_para(hoy):
    y, m, d = map(int, hoy.split('-'))
    nxt = ym_add(y, m, 1)
    out = []
    for due in (1, 5, 10, 28, 31):
        if due > d:   # la cuota de este mes todavía no vence: la anotamos igual (pagada) para que se pueda adelantar
            pass
        for k in (2, 3, 6):          # cuotas que faltan contando la de este mes
            for frac in ('completo', 'medias', 'de_mas'):
                c = 20000
                a = {'completo': c, 'medias': c // 2, 'de_mas': 2 * c}[frac]
                if frac == 'de_mas' and k < 3: continue
                B0 = k * c
                deb = K.cuo('t', 'Tele', k, c, due)
                pagos = [pago_mes('n1', 't', hoy, c), pago_mes('n2', 't', hoy, a, mes=nxt)]
                B = B0 - c - a
                debe = []
                rest = B
                if a < c:
                    debe.append(nxt); rest -= (c - a)
                j = 2
                while rest > 0.005:
                    debe.append(ym_add(y, m, j)); rest -= c; j += 1
                out.append({'id': f'{hoy}_d{due}_k{k}_{frac}', 'debt': dict(deb, balance=B), 'pagos': pagos, 'esperado': debe})
    return out

def caso_fecha(hoy):
    async def f(nueva):
        R = {'info_n': 0, 'info_malos': []}
        C = casos_para(hoy)
        ctx, pg, errs = await abrir(nueva, K.base('es'), hoy)
        try:
            for x in C:
                e = est([x['debt']], x['pagos'], payday=10)
                got = await pg.evaluate("""(e)=>{S=Object.assign(S,JSON.parse(JSON.stringify(e)));const ics=remindersICS();const d=S.debts[0],mp=monthPayments(),k=cuoEndOf(d,mp);
                    return {ics, termina:Math.floor(k/12)+'-'+String(k%12+1).padStart(2,'0'), cuoLeft:cuoLeft(d)}}""", e)
                c = K.leer_ics(got['ics'], 't')
                meses = c['meses'] if c else []
                R['info_n'] += 1
                if meses != x['esperado']:
                    R['info_malos'].append({'id': x['id'], 'app': meses, 'modelo': x['esperado'], 'termina_pantalla': got['termina']})
            R['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        R['info_malos_por_tipo'] = {t: sum(1 for z in R['info_malos'] if z['id'].endswith(t)) for t in ('completo', 'medias', 'de_mas')}
        R['info_total_por_tipo'] = {t: sum(1 for z in C if z['id'].endswith(t)) for t in ('completo', 'medias', 'de_mas')}
        return R
    return f

CASOS = [(f'f_{h}', caso_fecha(h)) for h in ('2026-11-11', '2026-11-30', '2026-12-30')]
if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'barrido_cal'))
