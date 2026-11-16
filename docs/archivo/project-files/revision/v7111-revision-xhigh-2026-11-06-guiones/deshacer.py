"""Revisión v7.111 · punto 3: «Deshacer el último pago» desde la hoja «Historial de pagos» (v7.111) contra desde la tarjeta de Progreso (v7.110).
Mismo estado en las dos versiones (pagos anotados con la interfaz, reloj fijo 6 nov 2026). Toca los botones de verdad (page.click) y la confirmación.
Compara: saldos, pagos, stickers (S.earned), S.onbGone, la hoja que queda abierta y lo que muestra, Progreso debajo y el aviso.
Uso: python deshacer.py SALIDA.json"""
import asyncio, json, sys, copy
from playwright.async_api import async_playwright
from base import *

SNAP = r"""()=>{const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();
 const sh=document.getElementById('sheet'),b=document.getElementById('sheetBody'),q=s=>document.querySelector(s);
 const o={S:{debts:S.debts.map(d=>({id:d.id,name:d.name,bal:d.balance,onb:!!d.onb})),pays:S.payments.map(p=>p.id),earned:(S.earned||[]).slice().sort(),onbGone:S.onbGone?S.onbGone.id:null}};
 o.sheet={open:sh.classList.contains('open'),k:typeof SHCUR!=='undefined'&&SHCUR?SHCUR.k:null,h3:N((b.querySelector('h3')||{}).innerText),
   rows:[...b.querySelectorAll('#paysList .row-btn')].map(r=>r.getAttribute('data-p')),hero:q('#paysHero .big')?N(q('#paysHero .big').innerText):null,
   undo:!!b.querySelector('[data-action=undo-pay]'),stack:typeof SH!=='undefined'?SH.length:null};
 o.confirm=q('#confirm').classList.contains('open');
 const v=document.getElementById('view');
 o.view={tab:tab,paysRow:q('#view #paysRow .val')?N(q('#view #paysRow .val').innerText):(q('#view #paysRow')?'(sin cuenta)':null),
   paysCard:[...v.querySelectorAll('#paysCard .row-btn')].map(r=>r.getAttribute('data-p')),undoInView:!!v.querySelector('[data-action=undo-pay]'),
   stk:q('#view #stkCard .val')?N(q('#view #stkCard .val').innerText):null,int:q('#view #intCard .big')?N(q('#view #intCard .big').innerText):null,
   hrs:q('#view #jarHero .big')?N(q('#view #jarHero .big').innerText):null};
 const t=document.getElementById('toast');o.toast={on:t.classList.contains('on'),txt:N(t.innerText),ach:t.classList.contains('ach')};
 return o;}"""


def esc_basico():
    debts = [
        {'id': 'dA', 'onb': False, 'name': 'Tarjeta A', 'type': 'card', 'balance': 150000.5, 'min': 7500, 'apr': 36, 'due': 5, 'ins': 0},
        {'id': 'dB', 'onb': False, 'name': 'Préstamo B', 'type': 'loan', 'balance': 800000, 'min': 45000, 'apr': 18, 'due': 20, 'ins': 3200},
        {'id': 'dC', 'onb': False, 'name': 'Cuotas C', 'type': 'cuotas', 'balance': 30000, 'min': 10000, 'apr': 0, 'due': 12, 'ins': 0}]
    return base_estado(debts, 7500 + 45000 + 10000 + 20000)


async def pagar(pg, ids):
    out = []
    for i in ids:
        r = await pg.evaluate(JS_PAY, [i, None, None, False])
        out.append({'id': i, 'ok': r.get('ok'), 'total': r.get('total')})
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};tab='progress';render(true);}")
    await pg.wait_for_timeout(50)
    return out


async def deshacer(pg, ver, veces=1):
    """ver 110: el botón de la tarjeta; ver 111: la fila «Historial de pagos» y el botón al final de la hoja."""
    pasos = []
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};tab='progress';render(true);}")
    await pg.wait_for_timeout(50)
    if ver == 111:
        await pg.click('#view #paysRow [data-action=pays]')
        await pg.wait_for_timeout(450)
        pasos.append(('hoja abierta', await pg.evaluate(SNAP)))
    for k in range(veces):
        sel = '#sheet [data-action=undo-pay]' if ver == 111 else '#view #paysCard [data-action=undo-pay]'
        if not await pg.query_selector(sel):
            pasos.append((f'sin botón ({k+1})', await pg.evaluate(SNAP)))
            break
        await pg.click(sel)
        await pg.wait_for_timeout(120)
        txt = await pg.evaluate("()=>document.getElementById('confirmText').innerText")
        if await pg.evaluate("()=>document.getElementById('confirm').classList.contains('open')"):
            await pg.click('#confirmYes')
        await pg.wait_for_timeout(450)
        s = await pg.evaluate(SNAP)
        s['pregunta'] = txt
        pasos.append((f'después de deshacer {k+1}', s))
    return pasos


async def un_caso(br, url, ver, nombre, st, pagos, veces, crudo=None):
    ctx, pg, errs = await abrir(br, url)
    await cargar(pg, st, '2026-11-06')
    hechos = await pagar(pg, pagos) if pagos else []
    if crudo:
        await pg.evaluate(crudo)
    await pg.evaluate("()=>{save(true);tab='progress';render(true);}")
    antes = await pg.evaluate(SNAP)
    pasos = await deshacer(pg, ver, veces)
    # cerrar la hoja (como tocar afuera) y ver lo que queda
    await pg.evaluate("()=>{try{closeSheet()}catch(e){}}")
    await pg.wait_for_timeout(450)
    pasos.append(('después de cerrar', await pg.evaluate(SNAP)))
    await ctx.close()
    return {'caso': nombre, 'ver': ver, 'pagos': hechos, 'antes': antes, 'pasos': pasos, 'errores': errs}


GRP = r"""()=>{const a=S.debts.find(d=>d.id==='dA'),c=S.debts.find(d=>d.id==='dC');
 S.payments.push({id:'gx1',debt:'dA',date:'2026-11-06',total:20000,interest:0,ins:0,extra:true,grp:'gg1'});a.balance=cents(a.balance-20000);
 S.payments.push({id:'gx2',debt:'dC',date:'2026-11-06',total:10000,interest:0,ins:0,extra:true,grp:'gg1'});c.balance=cents(c.balance-10000);}"""


async def main():
    out = sys.argv[1]
    u110, u111 = servir(V110), servir(V111)
    casos = [
        ('tres pagos, deshacer uno', esc_basico(), ['dA', 'dB', 'dC'], 1, None),
        ('tres pagos, deshacer dos seguidos', esc_basico(), ['dA', 'dB', 'dC'], 2, None),
        ('un solo pago (el primero, con sticker)', esc_basico(), ['dA'], 1, None),
        ('un solo pago, deshacer dos veces', esc_basico(), ['dA'], 2, None),
        ('pago repartido (grp) al final', esc_basico(), ['dB'], 1, GRP),
        ('el pago que termina Cuotas C', esc_basico(), ['dC', 'dC', 'dC'], 1, None),
    ]
    res = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        for nombre, st, pagos, veces, crudo in casos:
            for ver, url in ((110, u110), (111, u111)):
                res.append(await un_caso(br, url, ver, nombre, copy.deepcopy(st), pagos, veces, crudo))
        await br.close()
    json.dump(res, open(out, 'w'), ensure_ascii=False, indent=1)
    # resumen: lo de S igual entre versiones, y la hoja
    for i in range(0, len(res), 2):
        a, b = res[i], res[i + 1]
        print('==', a['caso'])
        for (la, sa), (lb, sb) in zip(a['pasos'], [x for x in b['pasos'] if x[0] != 'hoja abierta']):
            sin_id = lambda x: {**x, 'pays': len(x['pays'])}   # los id de los pagos salen al azar (uid) en cada corrida
            igual = sin_id(sa['S']) == sin_id(sb['S'])
            print(f"  {la:28s} saldos, stickers y n.º de pagos iguales: {igual} | v110 hoja {sa['sheet']['open']} | v111 hoja {sb['sheet']['open']} k={sb['sheet']['k']} filas={len(sb['sheet']['rows'])} hero={sb['sheet']['hero']} botón={sb['sheet']['undo']} | pagos en S: {len(sb['S']['pays'])} | aviso110={sa['toast']['txt']!r} aviso111={sb['toast']['txt']!r}")
            if la.startswith('después de deshacer') or la.startswith('sin botón'):
                n = len(sb['S']['pays']); abierta = sb['sheet']['open'] and sb['sheet']['k'] == 'pays'
                al_dia = (abierta and n > 0 and sorted(sb['sheet']['rows']) == sorted(sb['S']['pays'])) or (not sb['sheet']['open'] and n == 0)
                print(f"     COMPROBACIÓN hoja del historial al día (filas = pagos, y cerrada si no hay pagos): {'pasa' if al_dia else 'FALLA'}")
            if not igual:
                print('     110', json.dumps(sa['S'], ensure_ascii=False)[:400]); print('     111', json.dumps(sb['S'], ensure_ascii=False)[:400])
        print('  errores', a['errores'][:3], b['errores'][:3])

if __name__ == '__main__':
    asyncio.run(main())
