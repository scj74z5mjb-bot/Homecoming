import asyncio, json, h
async def main():
    e = h.estado([h.deuda('v','Visa',0,20000,5)], [h.pago('p1','v','2026-10-31',300000)])
    async with h.Apps({'v116': h.APP116, 'v115': h.APP115}) as A:
        for d in ('2026-10-31','2026-11-01','2026-11-02','2026-11-16','2026-11-30'):
            for nm in ('v116','v115'):
                r = await A.medir(nm, e, d)
                print(nm, d, r['hoy'], r['L'], json.dumps(r['q']), r['p'], r['free'], r['left'])
        print(A.errs)
asyncio.run(main())
