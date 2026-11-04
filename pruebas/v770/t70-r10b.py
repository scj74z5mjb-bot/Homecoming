"""t70-r10b · spec 6q.2 R10b y 6q.3 N7, N9 y N10 (PRO-6 B, P3 «1 A, 2 B», cajitas 11 A y 12 A), al día con 6u.2 B9 (v7.80): la quincena de hoy y su frase.

Con 6u cambia la resta de la de hoy (B9): Gh = máx(0, Sgh − eh) + Oh, con Sgh lo anotado en los 5 grupos y Oh lo de «Otros» desde el 1 o el 16 (antes, 6q:
Gh = Qh + máx(0, Bh − eh), con Gustitos y Sin grupo enteros). Los gastos de los casos de 6q que eran «Sin grupo» o «Gustitos enteros» van a «Otros» (cuentan
enteros, así que sus números no cambian); «Comida» sigue contra la mitad de lo básico. Hay que tener los grupos guardados (B0): sin ellos no se resta nada
(B1d, «sin cajitas no se resta nada»). Casos nuevos de 6u: Gustitos contra la mitad de lo básico (n2_10_gustos_450, p3_gustos_150, p3_mezcla) y sin
grupos (p3_sin_grupos). Los estados guardan los grupos con el reparto de pro_ref.repartir (Σ a = lo básico).

Casos fijos del spec N9/N10:
  plan de la pregunta N2 (₡1,000,000; ₡700,000 del 1 al 15; lo básico ₡400,000; ahorro ₡200,000; q1 ₡500,000, q2 −₡100,000):
    hoy 20 sin gastos → la de hoy −₡100,000 y «Pasá ₡100,000»; hoy 10 con ₡450,000 de Gustitos → ₡50,000 sin frase;
    con ₡520,000 → −₡20,000 y «no alcanza por ₡20,000».
  caso 1 de P3 (₡300,000 del 1 al 15, sin deudas, plan ₡100,000 / ₡300,000, ₡150,000 de Gustitos el 10) → −₡50,000 y solo «Pasá ₡50,000».
  caso 2 (más ₡2,500) → −₡52,500 y «Pasá ₡52,500».
Bordes: el 15 es de la primera y el 16 de la segunda; lo del 1 al 15 no cuenta el 16; Comida ₡200,001 con la mitad de lo básico ₡200,001 da Gh = 0;
cuenta desde el 1 aunque el día de pago sea el 5 (I < L); desde el 16 con gastos, «Pasá» sale del plan. Y 150 al azar contra pro_ref.quincena.
Falla con la v7.66 (no hay proQuin). Mutantes: m15 a m19 de mutantes.py.

Al día con 6ad (v7.87, «anotar gratis»), a propósito:
  · 6ad.2 (DECIDIDO, Wilmer 1 nov 00:17:46Z, «Sí, que sumen siempre igual»): la cajita de hoy resta el mismo G que «Lo que te queda»: qh' = qh − G,
    con G = máx(0, Sg − M) + O del período de B4 (L ≤ d ≤ hoy, con todo lo básico), no Gh desde el 1 o el 16 contra la mitad. Reemplaza la resta de
    Gh de B9 y la regla de N7. Lo de arriba que dice «desde el 1 o el 16» y «contra la mitad de lo básico» ya no vale; los casos se quedan con su
    número nuevo escrito a mano. Se comprueba q1' + q2' = free − G.
  · 6ad.2 reemplaza B1d: sin grupos guardados también resta (p3_sin_grupos).
  · 6ad.2 «La frase de la quincena desde el 16» (Wilmer, 1 nov, tarjeta «A: usar la cajita»): desde el 16 «Pasá» sale de q1 y q2' = q2 − G (N9) y
    «Esta quincena no alcanza…» no sale nunca; del 1 al 15 sigue igual. Casos a mano: dia16_gasto (ahora «Pasá ₡50,000») y n2_20_gasto (₡101,000).
  · 6ad.2 nota E (Wilmer, 1 nov 11:16:56Z, «Arreglalo ok»): desde el 16 G se reparte por la fecha de cada gasto: G1 (de L al 15) la primera, G2 (el resto) la segunda;
    q1' = q1 − G1, q2' = q2 − G2 y la frase es «Pasá» con q1' y q2' (N9) todos los días. El segundo número de cada caso fijo es G de la quincena de hoy (G1 si h = 1, G2 si
    h = 2) y el tercero su cajita (q1' o q2'). Casos a mano nuevos al final de FIJOS (E_*), con los números escritos desde el spec.
  · 6ad.3: en la hoja de la quincena la fila de lo gastado muestra G con el nombre de B7, sin la línea chica «desde el 1» / «desde el 16».
De la revisión de la matemática del 21 oct (C1), con la hoja de la quincena abierta (*_hoja): M41 (la hoja con «Pasá…» del plan) y M42 («desde el 16» en la primera).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, leer_con, filas_peso, M, deuda, pago
from _azar import al_azar

D = datetime.date


def n2(g=(), **k):
    return est_pro(g, q={'on': True, 'a': 700000}, **dict(dict(salary=1000000, essentials=400000, fund={'balance': 0, 'monthly': 200000, 'log': []}, grp='auto'), **k))


def p3(g=(), **k):
    return est_pro(g, q={'on': True, 'a': 300000}, **dict(dict(salary=800000, essentials=400000, grp='auto'), **k))


def foto(g=(), **k):
    # el de la foto del spec: q1 = 1,000,000 − 400,000 = 600,000 y q2 = 500,000 − (400,000 + 450,000) = −350,000
    return est_pro(g, q={'on': True, 'a': 1000000}, **dict(dict(salary=1500000, essentials=800000, fund={'balance': 0, 'monthly': 450000, 'log': []}, grp='auto'), **k))


def n3(g=(), **k):
    # q1 = 450,000 − 200,000 = 250,000 y q2 = 550,000 − (200,000 + 200,000) = 150,000
    return est_pro(g, q={'on': True, 'a': 450000}, **dict(dict(salary=1000000, essentials=400000, fund={'balance': 0, 'monthly': 200000, 'log': []}, grp='auto'), **k))


def k39(pagado, marca=False):
    """v7.94 · spec 6ak.1 (el ejemplo de la página): te llegan ₡1,000,000, lo básico ₡400,000, gastos del año ₡28,708 (₡344,496 en diciembre), pago al mes ₡30,000
    (Tarjeta A ₡10,000 el 5, Tarjeta B ₡20,000 el 20), sin ahorro; PRO «Por quincena» ₡700,000. Se anota `pagado` a la Tarjeta A el 6 (con «Sí, era todo» si marca)."""
    ds = [deuda('dA', 'Tarjeta A', 'card', 500000 - pagado, 10000, 5, apr=0), deuda('dB', 'Tarjeta B', 'card', 500000, 20000, 20, apr=0)]
    pg = pago('k39', 'dA', '2026-10-06', pagado)
    if marca:
        pg['all'] = 1
    return est_pro((), q={'on': True, 'a': 700000}, debts=ds, payments=[pg], salary=1000000, essentials=400000, budget=30000, payday=30,
                   yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 344496, 'month': 12}], grp='auto')


G = lambda i, d, a, k='otros': gasto(i, d, a, k)
# (nombre, hoy, estado, (h, G de la quincena de hoy [G1 si h = 1, G2 si h = 2], su cajita [q1' o q2'], move, short))
FIJOS = [
    ('n2_20', D(2026, 10, 20), n2(), (2, 0, -100000, 100000, None)),
    ('n2_10_450', D(2026, 10, 10), n2([G(1, '2026-10-03', 450000)]), (1, 450000, 50000, None, None)),
    ('n2_10_520', D(2026, 10, 10), n2([G(1, '2026-10-03', 520000)]), (1, 520000, -20000, None, None)),  # spec 6an.6: q2' = -100,000 < 0, la hoja no dice «no alcanza»
    ('p3_1', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000)]), (1, 150000, -50000, 50000, None)),
    # spec 6an.6: la frase «Esta quincena no alcanza…» sigue cuando q1' < 0 y 0 ≤ q2' < −q1' (q1 = 100,000, q2' = q2 = 300,000, G1 = 450,000: q1' = −350,000, sin «Pasá»)
    ('p3_10_450', D(2026, 10, 10), p3([G(1, '2026-10-10', 450000)]), (1, 450000, -350000, None, 350000)),
    ('p3_2', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000), G(2, '2026-10-09', 2500)]), (1, 152500, -52500, 52500, None)),
    ('dia15', D(2026, 10, 15), p3([G(1, '2026-10-15', 150000)]), (1, 150000, -50000, 50000, None)),
    # 6ad.2 nota E: lo del 15 es de la primera (G1 = ₡150,000, G2 = 0): Primera 100,000 − 150,000 = −50,000, Segunda 300,000 y «Pasá ₡50,000»
    # (con la regla de 2883cd89 la Segunda era 150,000 y no había frase; con la anterior, 300,000 y tampoco)
    ('dia16', D(2026, 10, 16), p3([G(1, '2026-10-15', 150000)]), (2, 0, 300000, 50000, None)),
    # 6ad.2 «La frase de la quincena desde el 16»: q1 = 100,000, q2 = 300,000, G = 350,000, q2' = −50,000 y q1 ≥ 50,000: «Pasá ₡50,000»
    # (antes «Esta quincena no alcanza…» con (2, 350000, −50000, None, 50000))
    ('dia16_gasto', D(2026, 10, 16), p3([G(1, '2026-10-16', 350000)]), (2, 350000, -50000, 50000, None)),
    ('comida_mitad', D(2026, 10, 20), p3([G(1, '2026-10-16', 200001, 'comida')], essentials=400001), (2, 0, 299999, None, None)),
    # 6ad.2: Comida ₡200,002 contra todo lo básico (₡400,001), no contra la mitad: G = 0 (antes Gh = 1; «se pierde el aviso … en esta mitad»)
    ('comida_mas', D(2026, 10, 20), p3([G(1, '2026-10-16', 200002, 'comida')], essentials=400001), (2, 0, 299999, None, None)),
    # 6ad.2: con día de pago el 5 el período empieza el 5 (B4); lo del 2 ya no cuenta: G = 0 (antes contaba desde el 1: (1, 150000, −50000, 50000, None))
    ('desde_1_con_L5', D(2026, 10, 10), p3([G(1, '2026-10-02', 150000)], payday=5), (1, 0, 100000, None, None)),
    # 6ad.2 «La frase de la quincena desde el 16»: q1 = 500,000, q2 = −100,000, G = 1,000, q2' = −101,000: «Pasá ₡101,000» (antes ₡100,000, con q2 sin restar G)
    ('n2_20_gasto', D(2026, 10, 20), n2([G(1, '2026-10-17', 1000)]), (2, 1000, -101000, 101000, None)),
    ('futuro', D(2026, 10, 10), p3([G(1, '2026-10-11', 150000)]), (1, 0, 100000, None, None)),
    # 6u.2 B9 (casos nuevos, a mano): q1 y q2 del plan salen de N6 y no cambian; lo que cambia es lo que resta la de hoy
    # n2: q1 = 700,000 − 200,000 = 500,000 y q2 = 300,000 − (200,000 + 200,000) = −100,000. 6ad.2: Gustitos 450,000 contra M = 400,000 (antes contra
    # eh = 200,000, Gh = 250,000): G = 50,000, la de hoy 450,000; «Pasá ₡100,000» (con q1' y q2, N9)
    ('n2_10_gustos_450', D(2026, 10, 10), n2([G(1, '2026-10-03', 450000, 'gustos')]), (1, 50000, 450000, 100000, None)),
    # p3: q1 = 300,000 − 200,000 = 100,000; Gustitos 150,000 ≤ eh = 200,000: Gh = 0 (con 6q restaba 150,000)
    ('p3_gustos_150', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000, 'gustos')]), (1, 0, 100000, None, None)),
    # 6ad.2: Casa 100,000 + Gustitos 150,000 = Sg 250,000 ≤ M = 400,000 (antes contra eh: 50,000 de más), más Otros 20,000: G = 20,000, la de hoy 80,000 y
    # q2 = 300,000: ni «Pasá» ni «no alcanza» (antes Gh = 70,000 y la de hoy 30,000)
    ('p3_mezcla', D(2026, 10, 10), p3([G(1, '2026-10-05', 100000, 'casa'), G(2, '2026-10-06', 150000, 'gustos'), G(3, '2026-10-07', 20000, 'otros')]),
     (1, 20000, 80000, None, None)),
    # 6ad.2 (reemplaza «B1d aplicado a B9»): sin grupos guardados hay tarjeta (inc > 0 y ess > 0) y «Otros» resta entero: G = 150,000, la de hoy −50,000
    # y «Pasá ₡50,000» (como p3_1)
    ('p3_sin_grupos', D(2026, 10, 10), p3([G(1, '2026-10-10', 150000)], grp=None), (1, 150000, -50000, 50000, None)),
    # ---- 6ad.2 nota E, a mano desde el spec (período desde el 30 sep salvo que se diga otro día de pago)
    # el ejemplo de la nota E: q1 = 250,000, q2 = 150,000; Otros ₡372,000 el 5 (G1), hoy 16: Primera −122,000, Segunda 150,000 y «Pasá ₡122,000»
    ('E_nota_E', D(2026, 10, 16), n3([G(1, '2026-10-05', 372000)]), (2, 0, 150000, 122000, None)),
    # el de la foto con ₡100,000 el 10 (G1) y nada después: Primera 500,000, Segunda −350,000, «Pasá ₡350,000»
    ('E_foto_100', D(2026, 10, 28), foto([G(1, '2026-10-10', 100000)]), (2, 0, -350000, 350000, None)),
    # y con ₡200,000 más el 20 (G2): Segunda −550,000 y sin frase (500,000 no alcanza)
    ('E_foto_300', D(2026, 10, 28), foto([G(1, '2026-10-10', 100000), G(2, '2026-10-20', 200000)]), (2, 200000, -550000, None, None)),
    # n2: ₡100,000 el 5 y ₡200,000 el 17, hoy 20: Primera 400,000, Segunda −300,000, «Pasá ₡300,000»
    ('E_dos_quincenas', D(2026, 10, 20), n2([G(1, '2026-10-05', 100000), G(2, '2026-10-17', 200000)]), (2, 200000, -300000, 300000, None)),
    # solo después del 16 (G2): todo a la segunda, como en 2883cd89: −100,000 − 160,000 y «Pasá ₡260,000»
    ('E_solo_despues', D(2026, 10, 20), n2([G(1, '2026-10-17', 160000)]), (2, 160000, -260000, 260000, None)),
    # día de pago el 10 (L = 10 oct), hoy 20: lo del 9 no cuenta; ₡90,000 el 11 (G1) y ₡40,000 el 18 (G2): Primera 410,000, Segunda −140,000, «Pasá ₡140,000»
    ('E_pago_10', D(2026, 10, 20), n2([G(1, '2026-10-09', 50000), G(2, '2026-10-11', 90000), G(3, '2026-10-18', 40000)], payday=10), (2, 40000, -140000, 140000, None)),
    # día de pago el 24, hoy 16: L = 24 sep (mes pasado); ₡80,000 el 26 sep (G1): Primera 420,000, Segunda −100,000, «Pasá ₡100,000»
    ('E_pago_24_mes_pasado', D(2026, 10, 16), n2([G(1, '2026-09-26', 80000)], payday=24), (2, 0, -100000, 100000, None)),
    # día de pago el 20, hoy 28: L = 20 oct, después del 15: ventana vacía, G1 = 0; ₡100,000 el 22 (G2): Segunda −200,000, «Pasá ₡200,000»
    ('E_pago_20_ventana_vacia', D(2026, 10, 28), n2([G(1, '2026-10-22', 100000)], payday=20), (2, 100000, -200000, 200000, None)),
    # día de pago el 15, hoy 16: L = 15 oct (no es después del 15): ₡60,000 el 15 (G1) y ₡30,000 el 16 (G2): Primera 440,000, Segunda −130,000, «Pasá ₡130,000»
    ('E_pago_15_hoy_16', D(2026, 10, 16), n2([G(1, '2026-10-15', 60000), G(2, '2026-10-16', 30000)], payday=15), (2, 30000, -130000, 130000, None)),
    # día de pago el 16, hoy 16: L = 16 oct, después del 15: ventana vacía; ₡60,000 el 16 (G2): Segunda −160,000, «Pasá ₡160,000»
    ('E_pago_16_hoy_16', D(2026, 10, 16), n2([G(1, '2026-10-16', 60000)], payday=16), (2, 60000, -160000, 160000, None)),
    # lo que se pasa de lo básico (Casa 300,000 + Comida 250,000 = 550,000 contra 400,000) antes del 16: G1 = 150,000, G2 = 0: Primera 350,000, Segunda −100,000, «Pasá ₡100,000»
    ('E_pasarse_antes_del_16', D(2026, 10, 19), n2([G(1, '2026-10-03', 300000, 'casa'), G(2, '2026-10-12', 250000, 'comida')]), (2, 0, -100000, 100000, None)),
    # con la Comida el 17: antes del 16 son 300,000 (no se pasa), con todo 550,000: lo que se pasa (150,000) es de G2: Primera 500,000, Segunda −250,000, «Pasá ₡250,000»
    ('E_pasarse_con_lo_de_despues', D(2026, 10, 19), n2([G(1, '2026-10-03', 300000, 'casa'), G(2, '2026-10-17', 250000, 'comida')]), (2, 150000, -250000, 250000, None)),
    # los dos nombres a la vez (B7): G1 = 150,000 (pasado) + 30,000 (Otros) = 180,000 «Otros y lo que te pasaste»; G2 = 20,000 «Otros»: Primera 320,000, Segunda −120,000
    ('E_nombres', D(2026, 10, 20), n2([G(1, '2026-10-05', 30000), G(2, '2026-10-06', 300000, 'casa'), G(3, '2026-10-07', 250000, 'comida'), G(4, '2026-10-18', 20000)]), (2, 20000, -120000, 120000, None)),
    # ---- v7.94 · spec 6ak.1 reemplaza 6y.1 (C1 de Revisión: la quincena del PRO), a mano desde el ejemplo del spec; hoy 20 oct, G = 0.
    # Primera = 700,000 − (200,000 lo básico + dA + 14,354 gastos del año) y Segunda = 300,000 − (200,000 + dB + 14,354), con D = dA + dB y «Lo que te queda» = 1,000,000 − 400,000 − D − 28,708.
    # ₡25,000 a la Tarjeta A (día 5): «Del 1 al 15» −₡25,000 y «Del 16» −₡20,000 (D = 45,000, lo que te queda ₡526,292): Primera 460,646, Segunda 65,646 (con 6y.1: dA = 10,000 y 475,646 / 50,646)
    ('k039_25', D(2026, 10, 20), k39(25000), (2, 0, 65646, None, None)),
    # ₡40,000 a la Tarjeta A: D = 60,000 (₡511,292), dA = 40,000 y dB = 20,000: Primera 445,646, Segunda 65,646
    ('k039_40', D(2026, 10, 20), k39(40000), (2, 0, 65646, None, None)),
    # control: ₡5,000 con «Sí, era todo» (la fila con marca sigue con lo pagado, no con su parte): D = 25,000, dA = 5,000 y dB = 20,000: Primera 480,646, Segunda 65,646
    ('k039_marca', D(2026, 10, 20), k39(5000, True), (2, 0, 65646, None, None)),
]
# v7.94 · spec 6ak.1: la Primera de cada caso k039 (q1'), escrita a mano; con la regla vieja (6y.1) los dos primeros darían 475,646 (la Primera no se movía con lo pagado de más)
PRIMERA_K039 = {'k039_25': 460646, 'k039_40': 445646, 'k039_marca': 480646}


# 6ad.2 nota E: la hoja de la quincena trae en cada caja su fila de G solo si es > 0, con el nombre de B7 de su parte: (G1, clave del nombre), (G2, clave)
O_ = 'bg_other'
HOJA_QUIN = {'n2_20': ((0, None), (0, None)), 'n2_10_450': ((450000, O_), (0, None)), 'n2_10_520': ((520000, O_), (0, None)), 'p3_1': ((150000, O_), (0, None)), 'p3_10_450': ((450000, O_), (0, None)),
             'dia15': ((150000, O_), (0, None)), 'dia16_gasto': ((0, None), (350000, O_)), 'dia16': ((150000, O_), (0, None)),
             'E_nota_E': ((372000, O_), (0, None)), 'E_foto_100': ((100000, O_), (0, None)), 'E_foto_300': ((100000, O_), (200000, O_)),
             'E_dos_quincenas': ((100000, O_), (200000, O_)), 'E_solo_despues': ((0, None), (160000, O_)), 'E_pago_10': ((90000, O_), (40000, O_)),
             'E_pago_24_mes_pasado': ((80000, O_), (0, None)), 'E_pago_20_ventana_vacia': ((0, None), (100000, O_)),
             'E_pago_15_hoy_16': ((60000, O_), (30000, O_)), 'E_pago_16_hoy_16': ((0, None), (60000, O_)),
             'E_pasarse_antes_del_16': ((150000, 'bg_over_row'), (0, None)), 'E_pasarse_con_lo_de_despues': ((0, None), (150000, 'bg_over_row')),
             'E_nombres': ((180000, 'bg_more_row'), (20000, O_))}
VER_HOJA = r"""async(L)=>{tab='savings';render();await new Promise(r=>setTimeout(r,300));const tx=e=>e?e.textContent.replace(/\s+/g,' ').trim():null;
  const abajo=tx(document.getElementById('pfQPh'));shQuin();await new Promise(r=>setTimeout(r,400));const b=document.getElementById('sheetBody');
  const o={abajo,hoja:tx(b.querySelector(':scope > p.body')),desde:tx(b.querySelector('.pf-qbox .runway small')),todo:tx(b),
    T:{move:t('pp_move'),short:t('pf_q_short'),since_1:t('pf_q_since_1'),since_16:t('pf_q_since_16'),spent:t('pp_spent_k'),bg_other:t('bg_other'),bg_over_row:t('bg_over_row'),bg_more_row:t('bg_more_row')},money:{}};
  L.forEach(x=>o.money[x]=money(x));
  o.cajas=[...b.querySelectorAll('.pf-qbox')].map(bx=>({id:bx.id,filas:[...bx.querySelectorAll('.runway')].map(r=>[tx(r.querySelector('span')),tx(r.querySelector('strong'))])}));closeSheet(true);await new Promise(r=>setTimeout(r,250));return o;}"""


COB = {'cajitas': 0, 'Gh_mayor_0': 0, 'sin_grupos_con_cajitas': 0, 'frase_pasa': 0, 'frase_no_alcanza': 0, 'h2_G1': 0, 'h2_G2': 0}


def comparar(est, hoy, app):
    if not app['has']:
        return ['sin proQuin']
    m = M.quincena(est, hoy, app['parts'], filas_peso(app))
    if m:
        COB['cajitas'] += 1
        COB['Gh_mayor_0'] += m['Gh'] > 0
        COB['sin_grupos_con_cajitas'] += not M.bg(est, hoy, app['parts'])['ok']
        COB['frase_pasa'] += m['move'] is not None
        COB['frase_no_alcanza'] += m['short'] is not None
        COB['h2_G1'] += m['h'] == 2 and m['G1'] > 0
        COB['h2_G2'] += m['h'] == 2 and m['G2'] > 0
    a = app['quin']
    if m is None or a is None:
        return [] if (m is None and a is None) else [{'app': a and [a.get('q1p'), a.get('q2p')], 'modelo': m and [m['q1p'], m['q2p']]}]
    # G1 y G2 se sacan de lo que muestra cada cajita (q − q'), no de campos que una app vieja no tiene: así una app anterior falla por el número, no por la clave
    a = dict(a, G1=a['q1'] - a['q1p'], G2=a['q2'] - a['q2p'])
    out = [{k: [a.get(k), m[k]]} for k in ('h', 'G1', 'G2', 'qh', 'q1p', 'q2p', 'move', 'short') if a.get(k) != m[k]]
    # 6ad.2 (decidido 1 nov 00:17:46Z) y 6ad.8: las dos cajitas suman siempre «Lo que te queda»: q1' + q2' = free − G (±0,50)
    G_ = M.bg(est, hoy, app['parts'])['G']
    if abs((a.get('q1p') or 0) + (a.get('q2p') or 0) - M.queda(app['parts'], G_)) > 0.5:
        out.append({'suman_lo_que_te_queda_6ad': [a.get('q1p'), a.get('q2p'), M.queda(app['parts'], G_)]})
    return out


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    for k, hoy, est, want in FIJOS:
        app = await leer_con(pg, est, hoy)
        q = app['quin'] if app['has'] else None
        got = None if not q else (q['h'], (q['q1'] - q['q1p']) if q['h'] == 1 else (q['q2'] - q['q2p']), q['q1p'] if q['h'] == 1 else q['q2p'], q['move'], q['short'])
        R[f'info_{k}'] = got if app['has'] else 'sin proQuin'
        R[f'ok_{k}'] = app['has'] and got == want and comparar(est, hoy, app) == []
        if k in PRIMERA_K039:   # v7.94 · spec 6ak.1: el número de la Primera, escrito a mano, y «Lo que te queda» = 1,000,000 − 400,000 − D − 28,708 con la D del spec
            D_ = {'k039_25': 45000, 'k039_40': 60000, 'k039_marca': 25000}[k]
            R[f'info_{k}_primera'] = q and q['q1p']
            R[f'ok_{k}_primera_a_mano'] = bool(q) and q['q1p'] == PRIMERA_K039[k] and app['parts']['debt'] == D_ and app['parts']['free'] == 571292 - D_
        if k in HOJA_QUIN:
            # (C1, M41 y M42) con la hoja de la quincena abierta: la frase de la hoja es la de debajo de las cajitas (N8, T20 A: «la misma frase»)
            # y la fila «Lo gastado» dice «desde el 1» del 1 al 15 y «desde el 16» después (70-Q21)
            (g1, c1), (g2, c2) = HOJA_QUIN[k]
            Mq = M.quincena(est, hoy, app['parts'], filas_peso(app))
            qs = (want[2] if want[0] == 1 else Mq['q1p'], want[2] if want[0] == 2 else Mq['q2p'])
            montos = [x for x in (want[3], want[4], g1, g2, abs(qs[0]), abs(qs[1])) if x]
            v = await pg.evaluate(VER_HOJA, montos)
            ph = None if want[3] is None and want[4] is None else v['T']['move' if want[3] is not None else 'short']
            R[f'info_{k}_hoja'] = v
            # 6ad.3 y nota E: cada caja trae su fila de G («Otros», «Lo que te pasaste» u «Otros y lo que te pasaste», con el nombre de B7 de SU parte) con el monto −G,
            # entre «Sale» y «Queda», solo si G > 0; sin la línea chica «desde el 1» / «desde el 16». Se busca la fila SOLO dentro de cada caja (no en todo el texto de la
            # hoja, donde «Otros» puede salir de otro lado). «Queda» es q1' o q2': la de hoy contra el caso a mano; la otra contra el modelo.
            sin_desde = v['desde'] is None and v['T']['since_1'] not in (v['todo'] or '') and v['T']['since_16'] not in (v['todo'] or '')
            nombres = {v['T']['bg_other'], v['T']['bg_over_row'], v['T']['bg_more_row']}
            fila_g = True
            for n, (gk, ck, qk) in enumerate(((g1, c1, qs[0]), (g2, c2, qs[1])), 1):
                caja = next((c['filas'] for c in v['cajas'] if c['id'] == f'pfQB{n}'), [])
                filas_g = [f for f in caja if f[0] in nombres or f[0] == v['T'].get('spent')]
                R[f'info_{k}_caja_{n}'] = caja
                if gk > 0:
                    fila_g = fila_g and len(filas_g) == 1 and filas_g[0][0] == v['T'][ck] and filas_g[0][1] == '−' + v['money'][str(gk)] and len(caja) == 4
                else:
                    fila_g = fila_g and filas_g == [] and len(caja) == 3
                fila_g = fila_g and bool(caja) and caja[-1][1] == (('−' + v['money'][str(-qk)]) if qk < 0 else v['money'][str(qk)])
            # v7.95 · spec 6an: la frase ya no va debajo de la cajita (v['abajo'], #pfQPh, tiene que ser None); la hoja trae la misma frase de siempre
            R[f'ok_{k}_hoja'] = (v['abajo'] is None and v['hoja'] == (ph and ph.replace('{amount}', v['money'][str(want[3] if want[3] is not None else want[4])]))
                                 and sin_desde and fila_g)
    vistos, malos = await al_azar(pg, 7711, comparar)
    R['info_azar'] = {'vistos': vistos, 'malos': malos[:6]}
    R['ok_azar'] = vistos > 0 and not malos
    R['info_cobertura'] = dict(COB)
    R['ok_control_cobertura'] = vistos < 100 or all(COB[k] > 0 for k in COB)
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r10b', caso)
