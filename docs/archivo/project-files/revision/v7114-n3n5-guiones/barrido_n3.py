"""barrido_n3.py · Revisión (matemática), 12 nov · N3, N4 y N5 (spec 6bs) contra la app, por funciones (sin pantalla).
python3 barrido_n3.py <carpeta app> <salida.jsonl> [SOLO_FECHA]
Estados: una compra a cuotas 'Tele' (c = 20,000 o 33,333.33), con k cuotas al empezar el mes (1, 2, 3, 6) y un extra de antes x (saldo no múltiplo),
lo pagado con el mes de hoy (p0: nada, a medias, exacto, lo de la fila, de más, en dos partes, «Sí, era todo») y lo adelantado al mes siguiente (p1),
día de pago 1, 15 o 31, en 4 fechas (11 nov, 30 nov, 1 dic con el adelanto del 11 nov, 27 feb). La app no deja anotar más que el saldo; saldo < ₡1 se salta
(DEUDA_EN_CERO). De la app se leen: el .ics (archivo y suscripción, solo los avisos de Tele y los UID de todo), cuoLeft, cuoEndOf, la línea del formulario
(cuoCalc sin tocar el campo), cuoEnding (Hoy), la fila del mes, monthDone, cuoShut si existe y el mes de «Tu lista» (tlData). La comparación la hace
analiza_n3.py con ref_n3.py."""
import asyncio, json, os, sys
sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114/p006')
from _p006 import abrir, est, pago_mes, deuda, async_playwright, CHROME, hacer_nueva  # noqa
from ref_n3 import r2, ym_add

FECHAS = ['2026-11-11', '2026-11-30', '2026-12-01', '2027-02-27']
FAM = {
    20000: dict(x=(0, 5000, 15000), p0=([], [5000], [15000], [19999], [20000], [25000], ['all', 10000]),
                p1=([], [5000], [15000], [19999], [20000], [10000, 10000], [40000])),
    33333.33: dict(x=(0, 0.67, 5000), p0=([], [10000], [33333], [33333.33], [33334], [16666.67, 16666.66]),
                   p1=([], [10000], [33333], [33333.33], [33334], [16666.67, 16666.66], [50000])),
}


def estados(hoy):
    M0 = hoy[:7]; M1 = ym_add(M0, 1)
    dia1 = hoy.endswith('-01')
    out = []
    for c, F in FAM.items():
        for k in (1, 2, 3, 6):
            for x in F['x']:
                Bs = r2(k * c - x)
                if Bs < 1:
                    continue
                for P0 in F['p0']:
                    todo = P0[:1] == ['all']
                    a0 = [v for v in P0 if v != 'all']
                    s0 = r2(sum(a0))
                    if s0 > Bs + .005:
                        continue
                    for P1 in F['p1']:
                        s1 = r2(sum(P1))
                        if s1 > r2(Bs - s0) + .005:
                            continue
                        B = r2(Bs - s0 - s1)
                        if B < 1:
                            continue
                        for due in (1, 15, 31):
                            pagos = []
                            for j, v in enumerate(a0):
                                p = pago_mes(f'm0{j}', 't', ('2026-11-11' if dia1 else M0 + '-01'), v, **({'mes': M0} if dia1 else {}))
                                if todo:
                                    p['all'] = 1
                                pagos.append(p)
                            for j, v in enumerate(P1):
                                pagos.append(pago_mes(f'm1{j}', 't', hoy, v, mes=M1))
                            d = deuda('t', 'Tele', 'cuotas', B, c, due, apr=0)
                            out.append({'id': f'{hoy}|c{c}|k{k}|x{x}|p0{"+".join(map(str, P0)) or "-"}|p1{"+".join(map(str, P1)) or "-"}|d{due}',
                                        'hoy': hoy, 'c': c, 'k': k, 'x': x, 'B': B, 'bA': r2(B + s1), 'p0': s0, 'p1': s1, 'all0': todo, 'due': due,
                                        'debts': [d], 'payments': pagos})
    return out


JS = r"""(L)=>L.map(e=>{S.debts=e.debts;S.payments=e.payments;S.budget=e.budget;
  const d=S.debts[0],mp=monthPayments();const keep=s=>{s=(s||'').replace(/\r\n[ \t]/g,'');const ev=s.split('BEGIN:VEVENT').slice(1);
    return {t:ev.filter(x=>/UID:homecoming-t[-@]/.test(x)).map(x=>'BEGIN:VEVENT'+x.split('END:VEVENT')[0]+'END:VEVENT'),uids:ev.map(x=>(x.match(/UID:([^\r\n]*)/)||[])[1])}};
  let ics,sub;try{ics=keep(remindersICS(false));sub=keep(remindersICS(true));}catch(err){return {err:String(err)}}
  const k=cuoEndOf(d,mp),r=document.createElement('div');let line='';try{cuoCalc(r,true,d.min,cuoLeft(d),d.due,d.balance,d);line=r.textContent;}catch(err){line='ERR '+err}
  const names=[...Array(12).keys()].map(i=>monthName(i).toLowerCase());let lm=null;const yy=(line.match(/\b(20\d\d)\b/)||[])[1];names.forEach((n,i)=>{if(line.toLowerCase().includes(n))lm=i});
  const row=mp.find(z=>z.d.id==='t')||{};let tlm=null;try{const T=tlData(),x=T&&T.live.find(z=>z.d.id==='t');if(x&&x.m>0){const q=new Date();q.setDate(1);q.setMonth(q.getMonth()+x.m-1+x.sh);tlm=q.getFullYear()+'-'+String(q.getMonth()+1).padStart(2,'0');}}catch(err){tlm='ERR '+err}
  return {ics,sub,faltan:cuoLeft(d),termina:Math.floor(k/12)+'-'+String(k%12+1).padStart(2,'0'),linea:yy&&lm!=null?yy+'-'+String(lm+1).padStart(2,'0'):'?'+line,
    ending:cuoEnding().some(x=>x.id==='t'),fila:{amount:row.amount,paid:!!row.paid},done:monthDone(d,mp),shut:typeof cuoShut==='function'?!!cuoShut(d,mp):null,tl:tlm,bal:d.balance};})"""


async def main(app_dir, salida, solo=None):
    fechas = [solo] if solo else FECHAS
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        with open(salida, 'w') as fo:
            for hoy in fechas:
                E = estados(hoy)
                e0 = est([deuda('t', 'Tele', 'cuotas', 100000, 20000, 15, apr=0)], [], payday=10, budget=20000)
                ctx, pg, errs = await abrir(nueva, e0, hoy)
                try:
                    for i in range(0, len(E), 60):
                        L = [{'debts': x['debts'], 'payments': x['payments'], 'budget': int(-(-x['c'] // 1))} for x in E[i:i + 60]]
                        R = await pg.evaluate(JS, L)
                        for x, rr in zip(E[i:i + 60], R):
                            x = {k: v for k, v in x.items() if k not in ('debts',)}
                            x['app'] = rr
                            fo.write(json.dumps(x, ensure_ascii=False) + '\n')
                    fo.write(json.dumps({'fecha': hoy, 'n': len(E), 'errores': [e for e in errs if 'favicon' not in e][:10]}, ensure_ascii=False) + '\n')
                finally:
                    await ctx.close()
                print(hoy, len(E), 'errores', len(errs), flush=True)
        await b.close()


if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None))
