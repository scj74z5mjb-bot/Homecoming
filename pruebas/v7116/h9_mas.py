"""H9 · 6bu.22 (Wil y revisión independiente, 21 nov): el resto entero va a «Para vos».

M = Math.round(amt). Va al plan = floor(M/2); Para vos = M − plan, también en dólares.
La mitad exacta amt/2 sigue yendo a simulate. Casos en ES y EN, con ₡ y $.
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

ETIQUETAS = {
    'es': ('Más al mes', 'Va al plan', 'Para vos'),
    'en': ('More a month', 'Goes to the plan', 'For you'),
}
CASOS_PLATA = [
    ('crc_impar', '₡', 1000010, '10', '₡100,001', '₡50,000', '₡50,001'),
    ('crc_cuarto', '₡', 1450000, '12,125', '₡175,813', '₡87,906', '₡87,907'),
    ('crc_impar_2', '₡', 1000030, '10', '₡100,003', '₡50,001', '₡50,002'),
    ('crc_exacto', '₡', 1450000, '12,5', '₡181,250', '₡90,625', '₡90,625'),
    ('usd_medio', '$', 1010, '10', '$101', '$50', '$51'),
    ('usd_chico', '$', 500, '1', '$5', '$2', '$3'),
    ('crc_par_tras_redondeo', '₡', 500050, '3', '₡15,002', '₡7,501', '₡7,501'),
]


async def hoja(pg, valor):
    await K.ev(pg, "()=>{closeSheet(true);shWhatIf('raise')}", 600)
    await pg.fill('#wAmt', valor)
    await C.esperar(pg, 400)
    return C.norm(await pg.evaluate("()=>document.getElementById('wRes').innerText"))


async def c_reparto(b):
    R = {}
    for nombre, cur, salario, pct, mas, plan, tuyo in CASOS_PLATA:
        for lang in ('es', 'en'):
            est = C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36)],
                           budget=60000, salary=salario, cur=cur, lang=lang)
            ctx, pg, errs = await C.abrir(b, est, lang=lang)
            if nombre == 'crc_impar' and lang == 'es':
                await pg.evaluate("""()=>{window.__presupuestos=[];const original=simulate;
                    simulate=function(ds,budget,...rest){__presupuestos.push(budget);return original(ds,budget,...rest)}}""")
            texto = await hoja(pg, pct)
            etiquetas = ETIQUETAS[lang]
            esperado = [mas, plan, tuyo]
            detalles = [f'{e} {v}' for e, v in zip(etiquetas, esperado)]
            C.ok(R, f'{lang}_{nombre}_reparto_y_suma', texto and all(d in texto for d in detalles),
                 {'esperado': detalles, 'recibido': texto})
            if nombre == 'crc_impar' and lang == 'es':
                presupuestos = await pg.evaluate('()=>window.__presupuestos')
                C.ok(R, 'control_simulate_conserva_la_mitad_exacta',
                     any(abs(x - 110000.5) < 1e-7 for x in presupuestos), presupuestos)
            R[f'errores_{lang}_{nombre}'] = errs
            await ctx.close()
    return R


CASOS = [('reparto', c_reparto)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/h9_mas.py (spec 6bu.22, H9)')
