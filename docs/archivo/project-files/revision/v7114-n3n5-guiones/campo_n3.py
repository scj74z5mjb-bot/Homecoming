"""campo_n3.py · Revisión (matemática), 12 nov · spec 6bs.4: el saldo al editar «¿Cuántas cuotas faltan?» (y la cuota) en «Cambiar» y en Armá tu plan.
python3 campo_n3.py <carpeta app>
Por la pantalla: se abre la hoja, se escribe en los campos (evento input), se lee la línea «Te faltan …» y se guarda; se lee el saldo guardado.
Esperado (6bs.4): sin tocar, el saldo no cambia; con N' (o con otra cuota q), F + q × (N' − a), con F y a de la compra guardada; N' < a: q × N'."""
import asyncio, json, os, re, sys
sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114'); sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114/p006')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k2a_snap as K
from _p006 import *  # noqa


def estado(lang, bal, pagos, cuota=20000, due=20):
    e = K.base(lang)
    for d in e['debts']:
        if d['id'] == 't':
            d['balance'], d['min'], d['due'] = bal, cuota, due
    e['payments'] = [p for p in e['payments'] if p['debt'] != 't'] + list(pagos)
    return e


# (nombre, saldo, pagos, [(N' o None, cuota o None, esperado)])  — None: sin tocar ese campo
T_PAGOS = [pago_mes('n1', 't', '2026-11-05', 20000), pago_mes('a1', 't', '2026-11-11', 15000, mes='2026-12')]   # 6bs.4 punto 5: F = 5,000, a = 1, N = 5
D_PAGOS = [pago_mes('n1', 't', '2026-11-05', 5000), pago_mes('a1', 't', '2026-11-11', 5000, mes='2026-12')]     # dos meses a medias: F = 30,000, a = 2
S_PAGOS = [pago_mes('n1', 't', '2026-11-05', 20000)]                                                            # sin mes a medias
CASOS_C = [
    ('tele_6bs4', 80000, T_PAGOS, [(None, None, 80000), (6, None, 105000), (4, None, 65000), (1, None, 5000), (5, 25000, 105000), (5, None, 80000)]),
    ('dos_a_medias', 90000, D_PAGOS, [(None, None, 90000), (1, None, 20000), (2, None, 30000), (3, None, 50000), (5, None, 90000), (6, None, 110000)]),
    ('sin_medias', 100000, S_PAGOS, [(None, None, 100000), (6, None, 120000), (4, None, 80000), (5, 25000, 125000)]),
    ('irregular_sin_medias', 95000, S_PAGOS, [(None, None, 95000), (5, None, 95000), (6, None, 120000)]),
]


def fmt(n):
    return '₡' + f'{int(round(n)):,}'


def caso_cambiar(nombre, bal, pagos, pruebas):
    async def f(nueva):
        R = {}
        for i, (n, q, esp) in enumerate(pruebas):
            ctx, pg, errs = await abrir(nueva, estado('es', bal, pagos), '2026-11-11')
            try:
                await pg.evaluate("()=>shDebt('t')"); await esperar(pg, 700)
                antes = await pg.evaluate("()=>({campo:document.getElementById('dLeft').value,cuota:document.getElementById('dMin').value})")
                for sel, v in (('#sheet #dMin', q), ('#sheet #dLeft', n)):
                    if v is not None:
                        await pg.fill(sel, str(v)); await pg.dispatch_event(sel, 'input'); await esperar(pg, 250)
                linea = await pg.evaluate("()=>{try{debtCuoPreview()}catch(e){};const r=document.getElementById('dCuoR');return r&&r.style.display!=='none'?r.innerText.replace(/\\s+/g,' ').trim():null}")
                await pg.locator('#sheet [data-action=debt-save]').first.click(); await esperar(pg, 900)
                s = await estado_app(pg)
                d = next(x for x in s['debts'] if x['id'] == 't')
                faltan = await pg.evaluate("()=>cuoLeft(S.debts.find(x=>x.id==='t'))")
                R[f'info_{i}'] = {'campo': n, 'cuota': q, 'campo_antes': antes, 'linea': linea, 'saldo_guardado': d['balance'], 'esperado': esp, 'faltan_despues': faltan}
                R[f'ok_{i}_saldo'] = abs(d['balance'] - esp) < .006
                R[f'ok_{i}_linea'] = linea is not None and fmt(esp) in linea
                R[f'errores_{i}'] = K.ruido(errs)
            finally:
                await ctx.close()
        return R
    return f


def caso_arma(nombre, bal, pagos, pruebas):
    async def f(nueva):
        R = {}
        for i, (n, q, esp) in enumerate(pruebas):
            ctx, pg, errs = await abrir(nueva, estado('es', bal, pagos), '2026-11-11')
            try:
                await pg.evaluate("()=>wizOpen()"); await esperar(pg, 700)
                if not await pg.locator('#view [data-action=wiz-edit]').count():
                    await pg.locator('#view [data-action=wiz-next]').first.click(); await esperar(pg, 700)
                await pg.locator('#view [data-action=wiz-edit]').filter(has_text='Tele').first.click(); await esperar(pg, 700)
                for sel, v in (('#wMin', q), ('#wLeft', n)):
                    if v is not None:
                        await pg.fill(sel, str(v)); await pg.dispatch_event(sel, 'input'); await esperar(pg, 250)
                linea = await pg.evaluate("()=>{const r=document.getElementById('wCuoR');return r&&r.style.display!=='none'?r.innerText.replace(/\\s+/g,' ').trim():null}")
                await pg.locator('#view [data-action=wiz-add]').first.click(); await esperar(pg, 700)
                b = await pg.evaluate("()=>{const d=wiz.debts.find(x=>x.name==='Tele');return d?d.balance:null}")
                R[f'info_{i}'] = {'campo': n, 'cuota': q, 'linea': linea, 'saldo_en_el_plan': b, 'esperado': esp}
                R[f'ok_{i}_saldo'] = b is not None and abs(b - esp) < .006
                R[f'ok_{i}_linea'] = linea is not None and fmt(esp) in linea
                R[f'errores_{i}'] = K.ruido(errs)
            finally:
                await ctx.close()
        return R
    return f


CASOS = [('cambiar_' + n, caso_cambiar(n, b, p, t)) for n, b, p, t in CASOS_C] + [('arma_' + n, caso_arma(n, b, p, t)) for n, b, p, t in CASOS_C[:2]]
if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'campo_n3'))
