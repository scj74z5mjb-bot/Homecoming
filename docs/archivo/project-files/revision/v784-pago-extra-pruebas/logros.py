# Revisión de 6aa (v7.84): casos fijos de «Deshacer» y de logros con un pago repartido. Solo lee.
# Los esperados salen del spec 6aa.3 (extraCount cuenta un grp una vez; s_double no se gana con un grp solo; Deshacer quita todas las
# partes, la pregunta muestra el total y los saldos vuelven exactos), no del código.
# Uso: CHROME=... PRUEBAS=<carpeta pruebas> python logros.py <carpeta-de-la-app> <salida.json>
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, pago, estado, esperar  # noqa: E402
from _v764 import hacer_nueva, CHROME, FUENTE  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

SALIDA = sys.argv[2]

# Anota con la hoja real: monto, deuda, fecha y (si se pide) la del campo; toca el botón; devuelve lo que cambió.
ANOTAR = r"""async([el,monto,campo,fecha])=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),n=s=>String(s||'').replace(/\s+/g,' ').trim();
 window.__toasts=window.__toasts||[];if(!window.__tw){const _t=toast;toast=m=>{window.__toasts.push(m);_t(m)};window.__tw=1;}window.__toasts.length=0;
 closeSheet(true);await W(30);shExtra();await W(60);const a=$('xAmt');a.value=amtIn(monto);a.dispatchEvent(new Event('input',{bubbles:true}));
 if(el){const sd=$('xDebt');sd.value=el;sd.dispatchEvent(new Event('change',{bubbles:true}));}if(fecha){$('xDate').value=fecha;}
 const sr=$('xRest');if(campo!=null&&sr){sr.value=campo;sr.dispatchEvent(new Event('change',{bubbles:true}));}
 const o={elegida:$('xDebt').value,opciones:sr?[...sr.options].map(x=>x.value):null,aviso:n($('xPrev').textContent),boton:n($('xBtn')&&$('xBtn').textContent)};
 const n0=S.payments.length,e0=(S.earned||[]).slice();document.querySelector('[data-action="extra-confirm"]').click();await W(450);
 o.pagos=S.payments.slice(n0).map(p=>({debt:p.debt,total:p.total,grp:p.grp||null,cero:p.cero===undefined?null:p.cero,gave:p.gave||null,date:p.date}));
 o.nuevos_logros=(S.earned||[]).filter(x=>!e0.includes(x));o.earned=(S.earned||[]).slice();o.xc=extraCount();o.toasts=window.__toasts.slice();
 o.saldos=Object.fromEntries(S.debts.map(x=>[x.id,x.balance]));o.historial=document.querySelectorAll('#paysCard .pay-row, #paysCard [class*="pay"]').length;return o;}"""

DESHACER = r"""async([si])=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),n=s=>String(s||'').replace(/\s+/g,' ').trim();window.__toasts=window.__toasts||[];if(!window.__tw){const _t=toast;toast=m=>{window.__toasts.push(m);_t(m)};window.__tw=1;}window.__toasts.length=0;
 closeSheet(true);await W(30);const n0=S.payments.length,e0=(S.earned||[]).slice();const b=document.createElement('button');b.dataset.action='undo-pay';b.style.cssText='position:fixed;top:0;left:0;z-index:99999';document.body.appendChild(b);b.click();await W(150);
 const o={pregunta:n($('confirmText').textContent)};(si?$('confirmYes'):($('confirmNo')||document.querySelector('[data-action="confirm-no"]')||$('confirmYes').nextElementSibling||$('confirmYes').previousElementSibling)).click();await W(450);b.remove();
 o.quitados=n0-S.payments.length;o.logros_quitados=e0.filter(x=>!(S.earned||[]).includes(x));o.earned=(S.earned||[]).slice();o.xc=extraCount();o.toasts=window.__toasts.slice();
 o.saldos=Object.fromEntries(S.debts.map(x=>[x.id,x.balance]));o.pagos=S.payments.map(p=>p.id);return o;}"""

LEE = r"""()=>({saldos:Object.fromEntries(S.debts.map(x=>[x.id,x.balance])),earned:(S.earned||[]).slice(),xc:extraCount(),pagos:S.payments.length,
  orden:wiOrder().map(i=>S.debts[i].id),grps:S.payments.map(p=>p.grp||null),
  respaldo_ok:okShared(cleanPays(JSON.parse(JSON.stringify(shared())))),respaldo_grps:(cleanPays(JSON.parse(JSON.stringify(shared()))).payments||[]).map(p=>p.grp||null)})"""


def tres():
    return [deuda('a', 'Tarjeta A', 'card', 50000, 2500, 5, apr=24), deuda('b', 'Tarjeta B', 'card', 30000, 1500, 9, apr=24),
            deuda('c', 'Préstamo C', 'loan', 20000, 2000, 15, apr=24)]


async def main():
    R = {'app': os.path.basename(os.path.abspath(FUENTE)), 'casos': {}}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)

        # L1 · un pago repartido en 3 partes, el mismo día, sin otros pagos: extraCount 1, extra1 sí, s_double no; Deshacer quita las 3.
        ctx, pg, errs = await nueva(390, 844, est=estado(tres(), [], name='Ana', nameAsked=True, earned=[]))
        L = {'antes': await pg.evaluate(LEE)}
        o = L['antes']['orden']; tot = 50000 + 30000 + 20000
        el = o[0]; monto = {'a': 50000, 'b': 30000, 'c': 20000}[o[0]] + {'a': 50000, 'b': 30000, 'c': 20000}[o[1]] + 5000
        L['monto'] = monto; L['anotar'] = await pg.evaluate(ANOTAR, [el, monto, None, None]); L['despues'] = await pg.evaluate(LEE)
        L['no'] = await pg.evaluate(DESHACER, [False]); L['si'] = await pg.evaluate(DESHACER, [True]); L['final'] = await pg.evaluate(LEE)
        L['errores'] = list(errs); R['casos']['L1'] = L; await ctx.close()

        # L2 · el mismo pago repartido y después otro pago extra suelto el mismo día: extraCount 2 y s_double sí.
        ctx, pg, errs = await nueva(390, 844, est=estado(tres(), [], name='Ana', nameAsked=True, earned=[]))
        L = {'antes': await pg.evaluate(LEE)}; o = L['antes']['orden']; B = {'a': 50000, 'b': 30000, 'c': 20000}
        L['anotar1'] = await pg.evaluate(ANOTAR, [o[0], B[o[0]] + 1400, None, None])
        L['anotar2'] = await pg.evaluate(ANOTAR, [o[2], 1000, None, None]); L['despues'] = await pg.evaluate(LEE)
        L['si'] = await pg.evaluate(DESHACER, [True]); L['final'] = await pg.evaluate(LEE)
        L['errores'] = list(errs); R['casos']['L2'] = L; await ctx.close()

        # L3 · cinco pagos repartidos en días distintos: extra5 llega con el quinto (no con la quinta parte); Deshacer el quinto lo quita.
        ds = [deuda('s%d' % j, 'Chica %d' % j, 'card', 1000, 100, 3 + j, apr=24) for j in range(6)] + [deuda('g', 'Grande', 'loan', 500000, 20000, 20, apr=24)]
        ctx, pg, errs = await nueva(390, 844, est=estado(ds, [], name='Ana', nameAsked=True, earned=[], budget=60000))
        L = {'antes': await pg.evaluate(LEE), 'pasos': []}
        for j, f in enumerate(['2026-09-10', '2026-09-12', '2026-09-14', '2026-09-16', '2026-09-18']):
            info = await pg.evaluate(LEE); el = [i for i in info['orden'] if info['saldos'][i] > 0.005][0]
            x = await pg.evaluate(ANOTAR, [el, info['saldos'][el] + 100, None, f]); x['xc_leido'] = (await pg.evaluate(LEE))['xc']; L['pasos'].append(x)
        L['despues'] = await pg.evaluate(LEE); L['si'] = await pg.evaluate(DESHACER, [True]); L['final'] = await pg.evaluate(LEE)
        L['errores'] = list(errs); R['casos']['L3'] = L; await ctx.close()

        # L4 · recargar la página entre anotar y Deshacer: el grp se guarda y Deshacer igual quita las dos partes.
        ctx, pg, errs = await nueva(390, 844, est=estado(tres(), [], name='Ana', nameAsked=True, earned=[]))
        L = {'antes': await pg.evaluate(LEE)}; o = L['antes']['orden']; B = {'a': 50000, 'b': 30000, 'c': 20000}
        L['anotar'] = await pg.evaluate(ANOTAR, [o[0], B[o[0]] + 1400, None, None]); L['despues'] = await pg.evaluate(LEE)
        await pg.reload(); await esperar(pg, 900); L['recargado'] = await pg.evaluate(LEE)
        L['si'] = await pg.evaluate(DESHACER, [True]); L['final'] = await pg.evaluate(LEE)
        L['errores'] = list(errs); R['casos']['L4'] = L; await ctx.close()

        # L5 · con la de la bienvenida («onb») viva: ¿a dónde va lo que sobra? (solo se lee)
        ds = [deuda('r', 'Tarjeta BAC', 'card', 138600, 7000, 5, apr=36), deuda('o', 'Faltan de anotar', 'loan', 400000, 20000, 15, apr=30, onb=True)]
        ctx, pg, errs = await nueva(390, 844, est=estado(ds, [], name='Ana', nameAsked=True, earned=[], planDone=False))
        L = {'antes': await pg.evaluate(LEE)}
        L['anotar'] = await pg.evaluate(ANOTAR, ['r', 140000, None, None]); L['despues'] = await pg.evaluate(LEE)
        L['errores'] = list(errs); R['casos']['L5'] = L; await ctx.close()

        # L6 · dólares: la tolerancia y el cero en $ (6y.2: $1).
        ds = [deuda('u', 'Visa', 'card', 100.40, 10, 5, apr=30), deuda('v', 'Master', 'card', 50, 10, 9, apr=30)]
        ctx, pg, errs = await nueva(390, 844, est=estado(ds, [], name='Ana', nameAsked=True, earned=[], cur='$', salary=2000, essentials=800, budget=100))
        L = {'antes': await pg.evaluate(LEE)}; o = L['antes']['orden']
        L['anotar'] = await pg.evaluate(ANOTAR, ['u', 100.40 + 0.60, None, None]); L['despues'] = await pg.evaluate(LEE)
        L['si'] = await pg.evaluate(DESHACER, [True]); L['anotar2'] = await pg.evaluate(ANOTAR, ['u', 100.40 + 49.70, None, None])
        L['final'] = await pg.evaluate(LEE); L['errores'] = list(errs); R['casos']['L6'] = L; await ctx.close()
        await b.close()
    json.dump(R, open(SALIDA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('listo', SALIDA)

asyncio.run(main())
