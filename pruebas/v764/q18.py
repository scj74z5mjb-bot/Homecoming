"""q18 · L32 7c-a y 7c-b (8f 8 B; C31; Q13, Q14): el aguinaldo pasa a la hoja «Lo que te llega al mes» (f_salary), y el paso «Tu aguinaldo» de Hoy
abre esa hoja con el foco en su campo.

Qué mide (390 y 320 en español, 375 y 440×956 en inglés, 390 de noche):
  - Ajustes › «Lo que te llega al mes» abre la hoja (título f_salary) y, de arriba abajo: el campo del ingreso, sal_hint, una raya, «Tu aguinaldo»
    (agui_t), agui_sub, el campo del aguinaldo (el de la etiqueta agui_amount) y, con monto, la sugerencia agui_plan;
  - la hoja no trae el arte de las alas (el dibujo que la v7.63 usa en la tarjeta del aguinaldo, art('wings'));
  - la sugerencia es la misma que la v7.63 con los mismos datos. Se escribe aquí la de la v7.63 (corrida el 19 oct sobre d36e0d2, Tu plata) y mi
    modelo del spec (8f 8: «la cuenta no cambia»: a tu ahorro lo menor entre lo que falta para 3 meses de lo básico y la mitad; a la deuda que
    toca lo menor entre su saldo y el 70 % del resto; lo demás para vos), y las dos coinciden:
      A: ₡500,000 con ₡150,000 ahorrados → ₡250,000 / ₡150,000 a Visa / ₡100,000 · B: ₡1,000,000 con ₡1,100,000 → ₡100,000 / ₡150,000 / ₡750,000;
  - escribir otro monto y salir del campo lo guarda sin tocar «Guardar» (el estado guardado cambia) y la hoja muestra la sugerencia nueva;
  - «Atrás» (ob_back) después de eso cierra la hoja sin preguntar, y el monto queda guardado;
  - en noviembre (reloj: 10 nov 2026), sin aguinaldo, el paso «Tu aguinaldo» (st_agui_t) de Hoy abre esa hoja con el foco en el campo del aguinaldo.
Control: la hoja de f_salary abre con su campo y sal_hint; el paso «Tu aguinaldo» está en Hoy en noviembre; el modelo da lo mismo que la v7.63
(assert al cargar el archivo).
Con la v7.63 falla: la hoja de f_salary no trae el aguinaldo, y el paso lleva a Tu plata. «sin_las_alas» pasa en la v7.63 porque la hoja no tiene
nada del aguinaldo; una maqueta con las alas en la hoja la hace fallar.

Supuestos: «la deuda que toca» es Visa en EST con los dos caminos (es la de menor saldo y la de tasa más alta), así que el modelo no depende del
camino; la raya es un <hr>, un elemento de 3 px o menos de alto y de la mitad del ancho o más, o el borde de arriba del bloque del aguinaldo,
entre sal_hint y agui_t; el foco se lee en document.activeElement después de 800 ms.
v7.66 (spec 6o.2, C11; Wilmer 20 oct, «2A»): la hoja cambió a tres cajitas y «Cambiar», y esta prueba se puso al día en el mismo commit. Lo que ya no
vale se quitó: sal_hint, la raya, «Tu aguinaldo» (agui_t) y agui_sub (6o.2 a: salen y se borran), el orden de arriba abajo y «se guarda al salir del
campo» (6o.2 b: guarda «Guardar»). Lo que sigue: la hoja de f_salary trae el aguinaldo (la cajita ing_agui con el monto y ing_agui_when), sin las
alas; la sugerencia da los mismos montos de la v7.63, ahora en filas (ing_sug_fund, ing_sug_debt, ing_sug_you); otro monto por «Cambiar» y «Guardar»
se guarda y la hoja muestra la sugerencia nueva; «Atrás» cierra sin preguntar; el paso «Tu aguinaldo» abre la hoja con el foco en el campo agui_amount.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (EST, abierta, a_pestana, abrir_ajustes, cerrar_hoja, confirmacion_abierta, esperar, estado_app, js, money, solo_este, t,  # noqa: E402
                   texto_hoja, titulo_hoja, tocar_marcado)

V763 = {('es', 'A'): 'Con ₡500,000, te sugiero: ₡250,000 a tu ahorro, ₡110,000 a Visa, y ₡140,000 para vos. Diciembre también es para vivir.',
        ('es', 'B'): 'Con ₡1,000,000, te sugiero: ₡100,000 a tu ahorro, ₡110,000 a Visa, y ₡790,000 para vos. Diciembre también es para vivir.',
        ('en', 'A'): 'With ₡500,000, I suggest: ₡250,000 to your savings, ₡110,000 to Visa, and ₡140,000 for you. December is for living too.',
        ('en', 'B'): 'With ₡1,000,000, I suggest: ₡100,000 to your savings, ₡110,000 to Visa, and ₡790,000 for you. December is for living too.'}
FONDO_B = {'balance': 1100000, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 1100000}]}


def sugerencia(est, ag):
    r = lambda x: math.floor(x + 0.5)
    e, f = est['essentials'], est['fund']['balance']
    vivas = [d for d in est['debts'] if d['balance'] > .005 and d['type'] != 'cuotas']
    bola, ava = min(vivas, key=lambda d: d['balance']), max(vivas, key=lambda d: d['apr'])
    assert bola['id'] == ava['id']
    fondo = min(max(0, 3 * e - f), r(ag * .5))
    # v7.114, 6bn.7 «restando»: a Visa nunca más de lo que le falta después de su fila del mes. Visa ₡150,000 al 40 %: interés 5,000; su fila es el mínimo
    # 8,000 más lo de más del plan (100,000 − 63,000 de mínimos = 37,000), o sea 45,000 → le faltan 150,000 + 5,000 − 45,000 = 110,000 (a mano, no del motor)
    falta = bola['balance'] + r(bola['balance'] * bola['apr'] / 100 / 12) - (bola['min'] + (100000 - 63000))
    assert (bola['id'], falta) == ('c', 110000), (bola['id'], falta)
    deuda = min(bola['balance'], r((ag - fondo) * .7), falta)
    return {'amount': money(ag), 'fund': money(fondo), 'debt': money(deuda), 'name': bola['name'], 'you': money(ag - fondo - deuda)}


_PL = {'es': 'Con {amount}, te sugiero: {fund} a tu ahorro, {debt} a {name}, y {you} para vos. Diciembre también es para vivir.',
       'en': 'With {amount}, I suggest: {fund} to your savings, {debt} to {name}, and {you} for you. December is for living too.'}
# v7.114, spec 6bn.7 y 6bn.9: lo que el tope de «lo que falta» deja fuera del 70 % se ofrece al ahorro, «Podés ahorrar» con min(sobra, falta del ahorro).
# A mano, sin el modelo de arriba ni la app (lo básico ₡400,000 → 3 meses ₡1,200,000; a Visa le faltan ₡110,000):
#   A  ₡500,000 con ₡150,000 ahorrados: ahorro 250,000, resto 250,000, 70 % = 175,000 → sobra 175,000 − 110,000 = 65,000; al ahorro le faltan 1,200,000 − 150,000 − 250,000 = 800,000 → ₡65,000
#   A2 ₡1,000,000 (el monto nuevo de A): ahorro 500,000, resto 500,000, 70 % = 350,000 → sobra 240,000; al ahorro le faltan 550,000 → ₡240,000
#   B  ₡1,000,000 con ₡1,100,000 ahorrados: ahorro 100,000 y queda lleno (falta 0) → el control no sale
# Sin el tope de 6bn.7 (Visa recibe su saldo, 150,000) darían ₡25,000 y ₡200,000.
PODES = {'A': 65000, 'A2': 240000, 'B': None}


def podes_ok(txt, rotulo, monto):
    """El rótulo de 6bn.9 con su monto justo después de las tres filas; sin monto esperado, el rótulo no está."""
    return (rotulo + ' ' + money(monto)) in txt if monto is not None else rotulo not in txt


for (_l, _c), _v in V763.items():
    _e = EST(fund=FONDO_B) if _c == 'B' else EST()
    assert _PL[_l].format(**sugerencia(_e, 1000000 if _c == 'B' else 500000)) == _v, (_l, _c)

ALAS_JS = r"""
const S_=document.getElementById('sheet');if(!S_||!S_.classList.contains('open'))return null;
let alas=null;try{const d=document.createElement('div');d.innerHTML=art('wings');const i=d.querySelector('img,image');const src=i?(i.getAttribute('src')||i.getAttribute('href')||''):'';
  if(src)alas=[...S_.querySelectorAll('img,image')].some(x=>(x.getAttribute('src')||x.getAttribute('href')||'').slice(0,400)===src.slice(0,400))}catch(e){alas=null}
const a=document.activeElement,l=a&&a.id?S_.querySelector('label[for="'+a.id+'"]'):null;
return {alas,foco:l?l.textContent.trim():(a&&(a.id||a.tagName))}"""


def plano(s):
    return ' '.join((s or '').replace('\u00a0', ' ').replace('\u202f', ' ').split())


async def hoja_salario(pg):
    await abrir_ajustes(pg)
    return await tocar_marcado(pg, "const L=busca(view(),arg,'empieza');for(const e of L){const b=botonDe(e);if(b)return b}return null", await t(pg, 'f_salary'))


async def filas_esperadas(pg, sg):
    return [await t(pg, 'ing_sug_fund') + ' ' + sg['fund'], await t(pg, 'ing_sug_debt', name=sg['name']) + ' ' + sg['debt'], await t(pg, 'ing_sug_you') + ' ' + sg['you']]


async def boton_hoja(pg, texto):
    return await tocar_marcado(pg, "const L=busca(document.getElementById('sheet'),arg,'igual').map(e=>botonDe(e)||e).filter(vis);return L[L.length-1]||null", texto, espera=650)


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light'), (440, 956, 'en', 'light')):
        for c, extra in (('A', {}), ('B', {'fund': FONDO_B})):
            if c == 'B' and (W, tema) != (390, 'light'):
                continue
            k = f'{W}_{lang}_{tema}_{c}'
            ag = 500000 if c == 'A' else 1000000
            est = EST(lang=lang, theme=tema, aguinaldo=ag, aguiYear=2026, **extra)
            ctx, pg, errs = await nueva(W=W, H=H, est=est)
            ok = await hoja_salario(pg)
            R[f'ok_control_{k}_abre_f_salary'] = ok and await abierta(pg) and await titulo_hoja(pg) == await t(pg, 'f_salary')
            txt = plano(await texto_hoja(pg))
            R[f'info_{k}_texto'] = txt[:400]
            R[f'ok_{k}_esta_el_aguinaldo'] = (await t(pg, 'ing_agui') + ' ' + await t(pg, 'ing_agui_when') + ' ' + money(ag)) in txt   # v7.101 · spec 6ba.9 1 d: el aguinaldo es una fila: «Aguinaldo», «llega en diciembre» debajo y el monto a la derecha (antes la cajita: rótulo, monto, línea chica)
            sg = sugerencia(EST(**{x: est[x] for x in ('debts', 'essentials')}, fund=est['fund']), ag)
            R[f'ok_{k}_sugerencia_restando'] = all(f in txt for f in await filas_esperadas(pg, sg)) and _PL[lang].format(**sg) == V763[(lang, c)]
            R[f'ok_{k}_podes_ahorrar'] = podes_ok(txt, await t(pg, 'ing_sug_left'), PODES[c])   # spec 6bn.7 y 6bn.9
            d = await pg.evaluate(js(ALAS_JS)) or {}
            R[f'ok_{k}_sin_las_alas'] = d.get('alas') is False
            if c == 'A':
                # otro monto: «Cambiar», el campo del aguinaldo, «Guardar»
                nuevo = 1000000
                await boton_hoja(pg, await t(pg, 'r_change'))
                idg = await pg.evaluate("(L)=>{const l=[...document.querySelectorAll('#sheet label')].find(x=>x.textContent.trim()===L);return l?l.htmlFor:null}", await t(pg, 'agui_amount'))
                if idg:
                    await pg.fill('#' + idg, '1,000,000')
                    await boton_hoja(pg, await t(pg, 'save'))
                st = await estado_app(pg)
                R[f'ok_{k}_se_guarda_con_guardar'] = bool(idg) and bool(st) and round(st.get('aguinaldo') or 0) == nuevo
                sg2 = sugerencia(EST(**{x: est[x] for x in ('debts', 'essentials')}, fund=est['fund']), nuevo)
                esp = await filas_esperadas(pg, sg2)
                R[f'info_{k}_sugerencia_nueva'] = esp
                txt2 = plano(await texto_hoja(pg))
                R[f'ok_{k}_sugerencia_nueva_en_la_hoja'] = await abierta(pg) and all(f in txt2 for f in esp)
                R[f'ok_{k}_podes_ahorrar_nueva'] = podes_ok(txt2, await t(pg, 'ing_sug_left'), PODES['A2'])   # spec 6bn.7 y 6bn.9
                await boton_hoja(pg, await t(pg, 'ob_back'))
                st = await estado_app(pg)
                R[f'ok_{k}_atras_sin_preguntar'] = not await confirmacion_abierta(pg) and not await abierta(pg)
                R[f'ok_{k}_queda_guardado'] = bool(st) and round(st.get('aguinaldo') or 0) == nuevo
            await cerrar_hoja(pg)
            R[f'errores_{k}'] = errs; await ctx.close()
        # el paso «Tu aguinaldo» de Hoy, en noviembre
        k = f'{W}_{lang}_{tema}_paso'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema), reloj='2026-11-10T10:00:00-06:00')
        await a_pestana(pg, 'today')
        paso = await t(pg, 'st_agui_t')
        hay = await pg.evaluate(js("return busca(view(),arg,'empieza').some(e=>botonDe(e))"), paso)
        R[f'ok_control_{k}_esta_el_paso'] = hay
        if hay:
            await tocar_marcado(pg, "const L=busca(view(),arg,'empieza');for(const e of L){const b=botonDe(e);if(b)return b}return null", paso, espera=900)
            tit = await titulo_hoja(pg)
            d = await pg.evaluate(js(ALAS_JS))
            R[f'info_{k}'] = {'titulo': tit, 'hoja': d}
            R[f'ok_{k}_abre_la_hoja_del_ingreso'] = await abierta(pg) and tit == await t(pg, 'f_salary')
            R[f'ok_{k}_foco_en_el_aguinaldo'] = bool(d) and d.get('foco') == await t(pg, 'agui_amount')   # v7.66 · 66-Q4: con los campos abiertos
        await cerrar_hoja(pg)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q18', caso)
