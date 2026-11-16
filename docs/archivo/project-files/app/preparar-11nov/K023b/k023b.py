"""k023b.py · K023b: «Pagado ✓ −₡20,000» en verde y con «−» en «Tu mes» (Tu plata). Foto de hoy (v7.114) y dos opciones, día y noche,
con el contraste medido. No cambia la app: cada opción es una copia en /tmp con un cambio exacto.

Uso:  python k023b.py [etiqueta_hoy etiqueta_op2 etiqueta_op3]      (por defecto 3 4 5; P005 usa 1 y 2)
Estado (el de la foto vieja, pruebas/v7702/t11 caso a): salario ₡900,000, lo básico ₡400,000, ₡100,000 al mes a tres deudas; a «Tarjeta B» le
tocaban ₡45,000, se anotó ₡20,000 y se contestó «Sí, era todo» (pago con all:1); ahorro ₡20,000 al mes con ₡10,000 ya apartados. Reloj 28 oct 2026.
"""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..'))
from comun import copia, servir, abrir, ir, rotular, lado_a_lado, contraste, navegador, TMP

ET = sys.argv[1:4] if len(sys.argv) >= 4 else ['3', '4', '5']
RELOJ = '2026-10-28T10:00:00-06:00'


def d(id, name, type, bal, mn, due):
    return {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': bal, 'apr': 0, 'min': mn, 'due': due, 'ins': 0}


EST = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
       'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'swHint': True,
       'debts': [d('x', 'Tarjeta A', 'card', 30000, 5000, 10), d('y', 'Tarjeta B', 'card', 180000, 10000, 20), d('z', 'Préstamo C', 'loan', 500000, 25000, 25)],
       'fund': {'balance': 160000, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 150000}, {'id': 'f2', 'date': '2026-10-10', 'amount': 10000}]},
       'yearly': [{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}], 'aguinaldo': 0,
       'payments': [{'id': 'm0', 'debt': 'y', 'date': '2026-10-28', 'total': 20000, 'interest': 0, 'ins': 0, 'all': 1}],
       'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}

# opción «monto normal» · el monto y la flecha de las filas con ✓ en el color normal de la letra; el nombre sigue en verde y «Pagado ✓» en gris, como hoy; el «−» se queda
CSS_TINTA = ('.row-btn.done{color:var(--muted)}', '#payOrder .row-btn.ok .amt,#payOrder .row-btn.ok .chev{color:var(--text)}.row-btn.done{color:var(--muted)}')
# opción «sin menos» · sin «−» en las filas con ✓ (deudas y ahorro, a medias o completas); verde como hoy
SIN_MENOS = [("t('yv_row_paid'),neg(dRp),true)", "t('yv_row_paid'),money(dRp),true)"),
             ("neg(p.debt),debtsDone):mnFree()", "(debtsDone?money(p.debt):neg(p.debt)),debtsDone):mnFree()"),
             ("t('mn_o_fund_done'),neg(fRa),true)", "t('mn_o_fund_done'),money(fRa),true)"),
             ("fm>0?neg(fm):'',fundDone)", "fm>0?(fundDone?money(fm):neg(fm)):'',fundDone)")]
VARIANTES = [('3-hoy', ET[0], 'como está hoy (v7.114)', []), ('4-monto-normal', ET[1], 'monto en color normal', [CSS_TINTA]), ('5-sin-menos', ET[2], 'sin el «−»', SIN_MENOS)]

MEDIR = """()=>{const rgb=s=>{const m=s.match(/[\\d.]+/g).map(Number);return m};
  const fondo=e=>{while(e){const c=getComputedStyle(e).backgroundColor;const m=rgb(c);if(m.length<4||m[3]>0)return m.slice(0,3);e=e.parentElement}return [255,255,255]};
  const N=s=>String(s||'').replace(/\\s+/g,' ').trim();
  return [...document.querySelectorAll('#payOrder .row-btn')].map(r=>{const a=r.querySelector('.amt'),n=r.querySelector('.name'),s=r.querySelector('small');
    return {ok:r.classList.contains('ok'),nombre:N(n.childNodes[0].textContent),chica:s?N(s.textContent):'',monto:N(a.textContent),
      c_monto:rgb(getComputedStyle(a).color).slice(0,3),c_nombre:rgb(getComputedStyle(n).color).slice(0,3),c_chica:s?rgb(getComputedStyle(s).color).slice(0,3):null,fondo:fondo(r)}})
   .concat([{total:N(document.getElementById('mnTot').textContent)}])}"""


async def main():
    p, b = await navegador(); R = {}
    for nombre, et, nota, cambios in VARIANTES:
        base = servir(copia('k023b-' + nombre, cambios)); fotos = []
        for tema, tn in (('light', 'dia'), ('dark', 'noche')):
            ctx, pg, errs = await abrir(b, base, EST, tema=tema, reloj=RELOJ)
            await ir(pg, 'savings')
            await pg.evaluate("()=>{const e=document.getElementById('payOrder');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-16)}")
            await pg.wait_for_timeout(400)
            m = await pg.evaluate(MEDIR)
            for f in m:
                if 'fondo' in f:
                    f['contraste_monto'] = round(contraste(f['c_monto'], f['fondo']), 2); f['contraste_nombre'] = round(contraste(f['c_nombre'], f['fondo']), 2)
                    if f['c_chica']:
                        f['contraste_chica'] = round(contraste(f['c_chica'], f['fondo']), 2)
            R[f'{nombre}-{tn}'] = {'filas': m, 'errores': [e for e in errs if '404' not in e]}
            crudo = os.path.join(TMP, f'k023b-{nombre}-{tn}.png')
            await pg.screenshot(path=crudo)
            fotos.append(rotular(crudo, et, f'{nota} · {"día" if tn == "dia" else "noche"}', os.path.join(AQUI, f'{nombre}-{tn}.png')))
            await ctx.close()
        lado_a_lado(fotos, os.path.join(AQUI, f'{nombre}-dia-y-noche.jpg'))
    json.dump(R, open(os.path.join(AQUI, 'medidas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k, v in R.items():
        print(k, v['errores'])
        for f in v['filas']:
            if f.get('ok'):
                print('   ', f['nombre'], '|', f['chica'], '|', f['monto'], '| monto', f['contraste_monto'], 'nombre', f['contraste_nombre'], 'chica', f.get('contraste_chica'))
            elif 'total' in f:
                print('   ', f['total'])
    await b.close(); await p.stop()

asyncio.run(main())
