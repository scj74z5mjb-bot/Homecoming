"""k063/hueco10.py · hueco 10 de la auditoría K063 (/mnt/project-files/app/k063-inventario.md, «2. Huecos», punto 10).

Esas cifras solo morían en v7101test, que compara con el HTML de la v7.100 (V7100_REF): probaba que no cambiaron, no que estén bien.
Aquí cada número esperado sale de una cuenta escrita desde el spec (docs/HOMECOMING-v7-SPEC.md) y de los datos que pone la prueba.
De la app solo se usa lo que hace falta para LLEGAR (localStorage, tocar la fila, abrir la hoja) y para LEER (el DOM y las frases de I18N,
que son texto). Ningún número esperado se lee de la app. Lo corre k063test.py (SOLO=k10-siguiente,... corre uno); usa sus ayudas
(money, reparto, horas_de_pagos, meses_txt, estado, Nav), que llegan en K.

Las cuentas (en céntimos enteros; reloj fijo 28 oct 2026, 10:00 en Costa Rica):
  escalones()  spec punto 14 (l. 335) y 6q.9 b / P8 A (l. 3150): una semana de lo básico (e × 12 ÷ 52), 1, 2 y 3 meses; un escalón está
               cumplido si el ahorro ≥ escalón − ₡0,005.
  siguiente()  6n.5 a y e, 65-Q22, 6bz.7 (l. 5384 y 5395): el monto grande es el escalón hacia arriba; «Te faltan» = ⌈escalón − ahorro⌉;
               el mes = día 1 del mes de hoy + ⌈faltan ÷ ahorro al mes⌉ meses (600 meses = 50 años); sin ahorro al mes o más lejos, sin mes (6n.5 d, l. 2498; nota v7.50, l. 4580: «con menos de ₡1 al mes o más de 50 años»). Con los tres meses, «Tenés hoy» con «{n} de lo básico» y «Siguiente meta · 6 meses» (6r.4 a).
               «Llegás» va en corto y con mayúscula («Jun. 2027», 6r.4 a / 6p.7). La fila de Progreso: «Siguiente paso · faltan {amount}» (6cb.2).
  camino()     capital pagado (total − intereses − póliza, spec 160 y 6bh.3 b) ÷ (eso + lo que se debe hoy). Desde la v7.113 (spec 6bl.2): el %
               va hacia abajo en céntimos enteros, nunca más de 99 si queda alguna deuda con saldo > ₡0.005 y 100 si no queda ninguna
               (el ejemplo de l. 3259, «₡492,000 pagados de ₡16,712,000 · 3% pagado» con 2.94 %, es de antes de 6bl.2).
  semanas()    «Semanas con pagos»: cuántas semanas distintas tienen algún pago (l. 4640: «solo suma»). El spec no dice dónde empieza la
               semana: las fechas de aquí dan lo mismo con semanas que empiezan el lunes (ISO), el domingo o el 1 de enero (jueves a sábado
               de la misma semana, y una semana o más entre grupos). Ver «No comprobado».
  por_pagar()  6ba.3 1, 6ba.7, 6bg.4 y 6bh.3 (texto final): el plan del mes sale de los saldos de inicio del mes (hoy + lo pagado este mes,
               l. 3555); cada fila, reparto() de k063test (suma exacta y piso del banco); Faltan = máx(0, parte − lo pagado al colón,
               ⌈c − lo pagado⌉); con Faltan 0 la fila está pagada. «Por pagar» = suma de Faltan de las pendientes; «Pagaste» = lo pagado de
               cada fila al colón, sumado. Juntos dan el pago del mes.
  historial    spec 6l F4 (l. 769): la fecha en palabras («12 de setiembre», `date_dm`), los últimos primero; el nombre de la deuda, o el
               que guardó el pago si se quitó; monto = money(total); horas = spec 160 (horas_de_pagos). SUPUESTO (el spec no lo dice): una
               fecha de otro año lleva el año (`date_dmy`), y la hoja entera va del más nuevo al más viejo, como los gastos (70-Q12). Arriba (6ba.3 9, 6ba.7, 6bg.4): «Pagaste en total» = Σ money de cada pago; «Bajó la deuda» = Σ capital de cada pago al
               colón; intereses = la resta; «Intereses y pólizas» si algún pago tiene póliza; horas = Σ filas; «Pagos anotados». En Progreso,
               la fila «Historial de pagos · {n}» (6cb.2).

Casos:
  k10-siguiente  Progreso › «Siguiente paso · faltan …» y su hoja (título, monto grande, Tenés hoy, Te faltan, Ahorro al mes, Llegás):
                 semana, un mes, el margen de ₡0,005, sin ahorro al mes, a más de 50 años, con los tres meses, con ₡0,50 al mes (menos de ₡1)
                 y con el reloj el 31 de octubre (el mes cuenta desde el día 1)
  k10-camino     Hoy › cajita del % (con un pago al mes que no alcanza), Progreso › «Cuánto del camino llevás › {pct}%» y su hoja: «{paid} pagados de {total} · {pct}% pagado», «Semanas con pagos»,
                 «Pagos anotados» (13.59999 % → 14, hacia abajo 13; 6 pagos en 4 semanas)
  k10-porpagar   «Pagos de este mes»: «Por pagar» grande, «Pagaste {monto}» y las filas, con una fila pagada, una a medias (₡5,000.70) y una sin
                 pagar; y sin pagos
  k10-historial  Progreso › «Historial de pagos · {n}» y su hoja: cada fila (nombre, fecha, monto, horas) y lo de arriba, con céntimos,
                 intereses, póliza, un pago de 2025 y uno de una deuda quitada

Prueba de que puede fallar (7 nov 2026, v7.111 2a312312; n2 y n7 agregados por la revisión del 7 nov, Chromium 1243, letra del contenedor; un cambio por copia, que sale UNA vez en
index.html; «rojo» = la prueba falla con el mutante en esas claves, y con la app sin cambio pasa):
  | #   | mutante (antes → después)                                                                  | resultado (claves en false)                       |
  |-----|--------------------------------------------------------------------------------------------|---------------------------------------------------|
  | s1  | savNext: `const miss=Math.ceil(nxt[0]-f)` → `Math.round(…)`                                | rojo: fila y hoja_filas de semana, sin_mes, lejos, menos_de_1, dia31 (10) |
  | s2  | savNext: `d.setMonth(d.getMonth()+n)` → `…+n+1)` (+1 mes)                                  | rojo: hoja_filas de semana, mes, margen, dia31 (4) |
  | s3  | savNext: `f<x[0]-.005` → `f<x[0]` (sin el margen)                                          | rojo: fila, hoja_titulo y hoja_filas de margen (3) |
  | s4  | savNext: `amt:Math.ceil(nxt?nxt[0]:goal)` → `Math.round(…)`                                | rojo: hoja_titulo de margen y listo, fila de listo (3) |
  | s5  | hoja: `c(t('sn_miss'),money(x.miss))` → `money(x.miss+1)`                                  | rojo: hoja_filas de los 7 con faltan (7)          |
  | s6  | hoja: `c(t('f_fundm'),money(S.fund.monthly))` → `…+1`                                      | rojo: hoja_filas de semana, mes, margen, dia31 (4) |
  | s7  | Progreso: `t('sav_miss',{amount:money(sn.miss)})` → `money(sn.miss+1)`                     | rojo: fila de los 7 con faltan (7)                |
  | s8  | savNext: `Math.ceil(miss/S.fund.monthly)` → `Math.round(…)`                                | rojo: hoja_filas de semana y dia31 (2)            |
  | s9  | hoja: `c(t('fl_now'),money(f))` → `money(f+1)`                                             | rojo: hoja_filas de los 7 con faltan (7)          |
  | n2  | savNext: `S.fund.monthly>=1?` → `S.fund.monthly>0?` (₡0,50 al mes daría mes)               | rojo: hoja_filas y hoja_frase de menos_de_1 (2)    |
  | n7  | savNext: `d=today();d.setDate(1);if(n<=600)` → sin `d.setDate(1);` (reloj el 31)           | rojo: hoja_filas de dia31 (1)                     |
  | c1  | wayPct: `paid/start*100` → `Math.floor(paid/start*100)`                                    | rojo: fila_pct ×4 (v7.114: hoy_pct ya no existe, 6bq.5b 2) |
  | c2  | shWay: `pct:pct.toFixed(0)` → `pct:Math.floor(pct)`                                        | rojo: hoja_linea ×4                               |
  | c3  | shWay: `paid:money(paid)` → `money(paid+1)`                                                | rojo: hoja_linea ×4                               |
  | c4  | shWay: `total:money(start)` → `money(start+1)`                                             | rojo: hoja_linea ×4                               |
  | c5  | shWay: `String(activeWeeks())` → `String(activeWeeks()+1)`                                 | rojo: hoja_semanas_y_pagos ×4                     |
  | c6  | activeWeeks: `/6048e5` → `/12096e5` (semanas de 14 días)                                   | rojo: hoja_semanas_y_pagos ×4                     |
  | c7  | shWay: `String(S.payments.length)` → `…+1`                                                 | rojo: hoja_semanas_y_pagos ×4                     |
  | c8  | Progreso: `t('way_pct',{pct:pct.toFixed(0)})` → `{pct:Math.floor(pct)}`                    | rojo: fila_pct ×4                                 |
  | p1  | mpSplit: `left:mp.reduce(…,0)` → `…,1)` (+₡1 Por pagar)                                    | rojo: por_pagar ×3                                |
  | p2  | mpSplit: `paid:mp.reduce(…,0)` → `…,1)` (+₡1 Pagaste)                                      | rojo: pagaste ×3                                  |
  | p3  | monthPayments: `plan-Math.round(pX)` → `plan-Math.floor(pX)`                               | rojo: por_pagar y filas de medias (4)             |
  | p4  | monthPayments: `paidR=…Math.round(…)` → `Math.floor(…)`                                    | rojo: pagaste de medias (2)                       |
  | h1  | payRow: `money(p.total)` → `money(p.total+1)`                                              | rojo: monto ×21                                   |
  | h2  | payRow: `hrs(PH[p.id]||0)` → `hrs((PH[p.id]||0)+1)`                                        | rojo: horas ×21                                   |
  | h3  | dateWords: `{day:+m[3]` → `{day:+m[3]+1`                                                   | rojo: fecha ×21                                   |
  | h4  | dateWords: `?'date_dm':'date_dmy'` → `?'date_dmy':'date_dmy'` (siempre con año)            | rojo: fecha ×18 (el de 2025 no cambia)            |
  | h5  | Progreso: `door('pays',…,String(n))` → `String(n+1)`                                       | rojo: fila_progreso ×3                            |
  | h6  | shPays: `const tt=Math.round(p.total)` → `const tt=p.total` (redondear una vez)            | rojo: hoja_total y hoja_bajo_e_intereses (6)      |
  | h7  | shPays: `K+=k;` → `K+=k+1;`                                                                | rojo: hoja_bajo_e_intereses ×3                    |
  | h8  | shPays: `H+=PH[p.id]||0;` → `H+=(PH[p.id]||0)+1;`                                          | rojo: hoja_horas_y_pagos ×3                       |
  | h9  | paysSorted: del más nuevo → del más viejo                                                  | rojo: hoja_orden ×3                               |
  | h10 | payHours: `Math.floor(c/h+1e-9)` → `Math.round(c/h)`                                       | rojo: horas de 5 pagos y hoja_horas_y_pagos (18)  |
  | h11 | payRow: `d?d.name:(p.name||t('dh_gone_name'))` → `d?d.name:t('dh_gone_name')`              | rojo: nombre de h6 ×3                             |
  Con la v7.111 sin cambio (2a312312) pasa todo k063test (k1–k8 y los cuatro k10), con la letra del contenedor (Inter) y con la angosta
  (FONTCONFIG_FILE=$PWD/letra-angosta.conf, Liberation Sans), sin errores de consola. El modelo y la app coinciden en todo: ninguna
  diferencia que anotar (el «100%» de abajo es lo que el modelo también da: es un supuesto por decidir, no una diferencia). La corrida de mutantes: scratchpad mut10.py (copia de index.html por mutante, K063_HTML, SOLO=caso; 4 a la vez; 34 mutantes en 108 s).

Supuestos sin decidir (revisión del 7 nov, /mnt/project-files/revision/k063-hueco10-revisor-2026-11-07.md):
  - (resuelto en la v7.113, spec 6bl.2: el % del camino va hacia abajo y con tope de 99 si queda saldo; k10-camino lo exige con ₡300,000 pagados y ₡1,000 por pagar);
  - «Semanas con pagos»: la app cuenta semanas desde el 1 de enero de cada año (en 2026, de jueves a miércoles); el spec no define la semana;
  - el modelo ignora el redondeo `red` de la última cuota (6bh.3 b), las deudas que terminan este mes y los pagos con `all:1` («Sí, era
    todo»): los datos no los traen.

No comprobado: iPhone (SF Pro), WebKit. Las mitades exactas del % del camino (x.5): no hay dato que caiga ahí. Dónde empieza la semana (el spec no lo dice; la app cuenta semanas desde el 1 de enero de cada año:
el 31 dic 2025 y el 1 ene 2026 dan 2 semanas, y con semanas ISO darían 1; aquí no hay fechas así).
"""
import re

K = None   # k063test, lo pone k063test.py antes de correr


# ---------------------------------------------------------------- cuentas propias
def escalones(e):
    """spec punto 14: semana (e × 12 ÷ 52), 1, 2 y 3 meses. En céntimos con fracción exacta: (numerador, denominador)."""
    ce = K.c(e)
    return [((ce * 12, 52), 'goal_w'), ((ce, 1), 'goal_1'), ((ce * 2, 1), 'goal_2'), ((ce * 3, 1), 'goal_3')]


def techo(num, den):
    return -(-num // den)


def siguiente(f, e, m, I, lang, reloj):
    """lo que tiene que decir «Siguiente paso» (la fila de Progreso y la hoja). f, e, m en colones con céntimos."""
    cf = K.c(f)
    nx = None
    for (num, den), key in escalones(e):
        # cumplido si f ≥ escalón − 0,005 (medio céntimo): en céntimos × 2den, 2·den·cf ≥ 2·num − den
        if not (2 * den * cf >= 2 * num - den):
            nx = ((num, den), key); break
    if nx is None:
        num, den = escalones(e)[3][0]
        amt = techo(num, den * 100)                      # ⌈3e⌉ en colones
        filas = [(I['fl_now'], K.money(f), I['sav_months'].replace('{months}', K.meses_txt(f, e, I))),
                 (I['sn_next_goal'], I['n_months'].replace('{n}', '6'), '')]
        return {'titulo': I['goal_done'], 'big': '₡' + f'{amt:,}', 'filas': filas, 'tip': False,
                'fila_lab': I['goal_done'], 'fila_val': '₡' + f'{amt:,}'}
    (num, den), key = nx
    amt = techo(num, den * 100)                          # ⌈escalón⌉
    miss = techo(num - den * cf, den * 100)              # ⌈escalón − f⌉, en colones
    filas = [(I['fl_now'], K.money(f), ''), (I['sn_miss'], '₡' + f'{miss:,}', '')]
    tip = True
    if K.c(m) >= 100:                                    # ahorro al mes de ₡1 o más
        n = techo(miss * 100, K.c(m))                    # ⌈faltan ÷ ahorro al mes⌉
        if n <= 600:
            mi = int(reloj[5:7]) - 1 + n                 # día 1 del mes de hoy (el del reloj) + n meses (6bz.7)
            mes, anio = mi % 12, int(reloj[:4]) + mi // 12
            corto = I['months_abbr'].split(',')[mes]
            txt = I['date_my_short'].replace('{month}', corto).replace('{year}', str(anio))
            filas += [(I['f_fundm'], K.money(m), ''), (I['sn_when'], txt[:1].upper() + txt[1:], '')]
            tip = False
    return {'titulo': I[key], 'big': '₡' + f'{amt:,}', 'filas': filas, 'tip': tip,
            'fila_lab': I['sav_next_eb'], 'fila_val': I['sav_miss'].replace('{amount}', '₡' + f'{miss:,}')}


def capital(p):
    return max(0, K.c(p['total']) - K.c(p['interest']) - K.c(p['ins']))


def camino(debts, pagos):
    """(pagado, deuda de partida, %) en céntimos y el % redondeado al entero (mitades hacia arriba)."""
    pag = sum(capital(p) for p in pagos)
    sal = sum(K.c(d['balance']) for d in debts)
    tot = pag + sal
    # v7.113 · spec 6bl.2 (K063, Wilmer eligió «Hacia abajo, como cada deuda», 10 nov 02:20:20Z): un solo número para Hoy, Progreso y la hoja:
    # sin deuda de partida 0; con alguna deuda con saldo de más de ₡0.005 el % exacto hacia abajo (céntimos enteros) y nunca más de 99; sin ninguna, 100
    if not tot:
        pct = 0
    elif any(K.c(d['balance']) >= 1 for d in debts):
        pct = min(99, pag * 100 // tot)
    else:
        pct = 100
    return pag / 100, tot / 100, pct


def semanas(pagos):
    import datetime as D
    w = set()
    for p in pagos:
        d = D.date.fromisoformat(p['date'])
        iso = d.isocalendar()[:2]; dom = (d.year, int(d.strftime('%U'))); ene = (d.year, (d.timetuple().tm_yday - 1) // 7)
        w.add((iso, dom, ene))
    # las tres formas tienen que dar la misma cuenta con estos datos; si no, el caso no decide
    assert len({x[0] for x in w}) == len({x[1] for x in w}) == len({x[2] for x in w}) == len(w), 'la semana depende de dónde empieza: el caso no decide'
    return len(w)


def por_pagar(debts_inicio, pago_mes, pagos_mes):
    """filas del mes: {id: (pagada, monto que se ve)} y (por pagar, pagaste). debts_inicio: saldos de inicio del mes (al 0 %, sin póliza)."""
    parte = K.reparto(debts_inicio, pago_mes)
    filas, pp, pg = {}, 0, 0
    for i, d in enumerate(debts_inicio):
        px = sum(K.c(p['total']) for p in pagos_mes if p['debt'] == d['id'])     # céntimos
        cc = min(K.c(d['min']), K.c(d['balance']))
        al_colon = K.colones_redondo(px)
        falta = max(0, parte[i] - al_colon, techo(cc - px, 100)) if px else parte[i]
        if px and falta <= 0:
            filas[d['id']] = (True, al_colon); pg += al_colon
        else:
            filas[d['id']] = (False, falta); pp += falta; pg += al_colon
    return filas, pp, pg


def fecha_palabras(iso, I):
    y, m, d = (int(x) for x in iso.split('-'))
    mes = I['month_names'].split(',')[m - 1]
    if y == int(K.RELOJ[:4]):                          # el año de hoy, el del reloj
        return I['date_dm'].replace('{day}', str(d)).replace('{month}', mes)
    return I['date_dmy'].replace('{day}', str(d)).replace('{month}', mes).replace('{year}', str(y))


# ---------------------------------------------------------------- datos
E_ = 412345.67    # lo básico, con céntimos: la semana es ₡95,156.69307…
AHORRO = [   # (id, ahorro, ahorro al mes, lang, tema, ancho[, reloj si no es el de k063test])
    ('semana', 40000.35, 7450.60, 'es', 'light', 390),        # faltan ⌈55,156.34⌉ = 55,157; ⌈55,157 ÷ 7,450.60⌉ = 8 → jun. 2027
    ('mes', 150000.80, 37550.60, 'en', 'dark', 320),          # paso 1 mes: faltan 262,345; 7 meses → May 2027
    ('margen', 412345.667, 60000, 'es', 'dark', 440),         # a ₡0,003 del mes: cuenta como cumplido; paso 2 meses, faltan 412,346
    ('sin_mes', 300000.40, 0, 'es', 'light', 390),            # sin ahorro al mes: sin «Ahorro al mes» ni «Llegás», con la frase
    ('lejos', 40000.35, 50, 'en', 'light', 390),              # 1,104 meses: más de 50 años, como sin ahorro al mes
    ('listo', 1238037.26, 20000, 'es', 'light', 390),         # tres meses: «Tres meses: listo», ⌈1,237,037.01⌉ = 1,237,038
    ('menos_de_1', 95000.40, 0.50, 'es', 'light', 390),       # ₡0,50 al mes: menos de ₡1, sin mes (nota v7.50, l. 4580); faltan ₡157:
                                                              # con ₡0,50 serían 314 meses (menos de 50 años), así que solo el tope de ₡1 lo deja sin mes
    ('dia31', 40000.35, 7450.60, 'en', 'dark', 390, '2026-10-31T10:00:00-06:00'),   # el 31: día 1 de oct. + 8 = Jun 2027 (desde el 31 daría Jul)
]

def _datos():
    global DEUDAS_W, PAGOS_W, DEUDAS_M, PAGOS_M, INICIO_M, PAGOS_HX, DEUDAS_HX
    DEUDAS_W = [K.deuda('v', 'Visa', 300000.35, 15000, 9), K.deuda('p', 'Préstamo', 1094483.10, 45000, 18, type='loan')]
    PAGOS_W = [K.pago('w1', 'v', '2026-08-13', 40000.40, 2500.10), K.pago('w2', 'p', '2026-08-15', 60000, 12000.25, 4500),
               K.pago('w3', 'v', '2026-08-20', 25000.75), K.pago('w4', 'p', '2026-09-24', 100000.60, 9000),
               K.pago('w5', 'v', '2026-09-26', 15000.33), K.pago('w6', 'p', '2026-10-22', 30000.45, 18000.20, 4500)]
    # «Pagos de este mes»: las deudas de k063test (DEUDAS_C, pago ₡70,003) al inicio del mes; el Préstamo C pagado con su parte (₡30,001) y la
    # Tarjeta A a medias (₡5,000.70). Hoy guardan el saldo de después del pago.
    INICIO_M = [dict(d) for d in K.DEUDAS_C]
    PAGOS_M = [K.pago('m1', 'k', '2026-10-03', 30001), K.pago('m2', 'a', '2026-10-12', 5000.70), K.pago('m0', 'b', '2026-09-20', 20001)]
    DEUDAS_M = [dict(d, balance=round(d['balance'] - sum(p['total'] for p in PAGOS_M if p['debt'] == d['id'] and p['date'] >= '2026-10'), 2))
                for d in INICIO_M]
    # historial: los de k063test (PAGOS_H) más uno de 2025 y uno de una deuda que ya no está (guarda su nombre)
    DEUDAS_HX = [dict(d) for d in K.DEUDAS_C]
    PAGOS_HX = [dict(p) for p in K.PAGOS_H] + [K.pago('h0', 'a', '2025-12-18', 12000.50, 2000.25),
                                               K.pago('h6', 'zz', '2026-10-20', 7300.55, 300, name='Celular viejo')]


# ---------------------------------------------------------------- casos
async def c_siguiente(N, R):
    _datos()
    for cid, f, m, lang, tema, W, *rl in AHORRO:
        e = K.estado(lang, tema, fund={'balance': f, 'monthly': m}, essentials=E_)
        reloj0 = K.RELOJ; reloj = rl[0] if rl else reloj0
        K.RELOJ = reloj                                   # Nav.abrir fija el reloj con K.RELOJ; se devuelve enseguida
        try:
            pg = await N.abrir(e, W, caso='k10-siguiente')
        finally:
            K.RELOJ = reloj0
        tg = f'{cid}_{W}_{lang}_{tema}'
        I = await K.I18N(pg, lang)
        esp = siguiente(f, E_, m, I, lang, reloj)
        await K.tab(pg, 'progress')
        fila = await pg.evaluate("()=>{const b=document.getElementById('savNext');if(!b)return null;const l=b.querySelector('.dl'),v=b.querySelector('.val');return {lab:l&&l.innerText,val:v&&v.innerText}}")
        ok(R, f'fila_{tg}', fila and K.norm(fila['lab']) == K.norm(esp['fila_lab']) and K.norm(fila['val']) == K.norm(esp['fila_val']),
           {'visto': fila, 'esperado': [esp['fila_lab'], esp['fila_val']]})
        await K.texto_limpio(pg, R, 'progreso')
        await pg.locator('#savNext').scroll_into_view_if_needed(); await pg.click('#savNext'); await pg.wait_for_timeout(500)
        h = await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const q=x=>s.querySelector(x);"
                              "return {h3:(q('h3')||{}).innerText,big:(q('.big')||{}).innerText,tip:!!q('.sn-tip'),"
                              "filas:[...s.querySelectorAll('#snRows .runway')].map(r=>{const sp=r.querySelector('span').cloneNode(true),sm=sp.querySelector('small');"
                              "const sub=sm?sm.innerText:'';if(sm)sm.remove();return [sp.innerText,r.querySelector('strong').innerText,sub]})}}")
        ok(R, f'hoja_titulo_{tg}', h and K.norm(h['h3']) == K.norm(esp['titulo']) and K.norm(h['big']) == esp['big'],
           {'visto': h and [h['h3'], h['big']], 'esperado': [esp['titulo'], esp['big']]})
        vistas = [[K.norm(x) for x in r] for r in (h['filas'] if h else [])]
        esperadas = [[K.norm(x) for x in r] for r in esp['filas']]
        ok(R, f'hoja_filas_{tg}', vistas == esperadas, {'visto': vistas, 'esperado': esperadas})
        ok(R, f'hoja_frase_{tg}', h and h['tip'] == esp['tip'], {'visto': h and h['tip'], 'esperado': esp['tip']})
        await K.texto_limpio(pg, R, 'hoja_siguiente')


async def c_camino(N, R):
    _datos()
    pag, tot, pct = camino(DEUDAS_W, PAGOS_W)
    nsem = semanas(PAGOS_W)
    ok(R, 'modelo_camino', (K.money(pag), K.money(tot), pct, nsem) == ('₡219,502', '₡1,613,985', 13, 4), [K.money(pag), K.money(tot), pct, nsem])
    # con ₡1,000 al mes (no alcanza los mínimos: el plan no termina) Hoy no tiene «Se va primero» y su cajita es la del % (spec l. 3940)
    for lang, tema, W, pago_mes in (('es', 'light', 390, 70000), ('en', 'dark', 320, 70000), ('es', 'dark', 440, 1000), ('en', 'light', 390, 1000)):
        pg = await N.abrir(K.estado(lang, tema, DEUDAS_W, pago_mes, PAGOS_W), W, caso='k10-camino'); tg = f'{W}_{lang}_{tema}_{pago_mes}'
        I = await K.I18N(pg, lang)
        if pago_mes == 1000:
            # v7.114 · spec 6bq.5b 2 (M2): Hoy con 2 cajitas; se quitaron «Se va primero» y «Tu camino» (#firstMini, #wayMini): el % del camino sigue en
            # Progreso, que se comprueba abajo (fila_pct). Antes (spec l. 3940) la cajita de Hoy decía el mismo %: ahora se comprueba que no está.
            wm = await pg.evaluate("()=>[!!document.getElementById('wayMini'),!!document.getElementById('firstMini'),document.querySelectorAll('#hoyCajitas .cajita').length]")
            ok(R, f'hoy_sin_tu_camino_6bq5b_{tg}', wm == [False, False, 2], {'visto': wm, 'esperado': [False, False, 2]})
            await K.texto_limpio(pg, R, 'hoy')
        await K.tab(pg, 'progress')
        d = await pg.evaluate("()=>{const b=document.querySelector('#jarHero [data-action=way]');if(!b)return null;const v=b.querySelector('.val');return v&&v.innerText}")
        ok(R, f'fila_pct_{tg}', d is not None and K.norm(d) == I['way_pct'].replace('{pct}', str(pct)), {'visto': d, 'esperado': pct})
        await K.texto_limpio(pg, R, 'progreso')
        await pg.click('#jarHero [data-action=way]'); await pg.wait_for_timeout(500)
        h = await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const b=s.querySelector('p.body');"
                              "return {linea:b&&b.innerText,filas:[...s.querySelectorAll('#wayRows .runway')].map(r=>[r.querySelector('span').innerText,r.querySelector('strong').innerText])}}")
        lin = K.sin_tags(I['prog_paid'].replace('{paid}', K.money(pag)).replace('{total}', K.money(tot)).replace('{pct}', str(pct)))
        ok(R, f'hoja_linea_{tg}', h and K.norm(h['linea']) == lin, {'visto': h and h['linea'], 'esperado': lin})
        fe = [[K.norm(I['active_weeks']), str(nsem)], [K.norm(I['pay_count']), str(len(PAGOS_W))]]
        fv = [[K.norm(a), K.norm(b)] for a, b in (h['filas'] if h else [])]
        ok(R, f'hoja_semanas_y_pagos_{tg}', fv == fe, {'visto': fv, 'esperado': fe})
        await K.texto_limpio(pg, R, 'hoja_camino')
    # v7.113 · spec 6bl.2 caso 1 (decidido por Wilmer, 10 nov 02:20:20Z; antes «SIN DECIDIR»): una deuda de ₡301,000 con ₡300,000 de capital pagado (queda ₡1,000):
    # 99 % en Progreso, en la hoja y en Deudas (antes la fila y la hoja decían 100 % y el carrusel 99 %). Los números salen del modelo hacia abajo, no de la app.
    du = [K.deuda('u', 'Tienda', 1000, 1000, 15)]; pu = [K.pago('u1', 'u', '2026-10-05', 300000)]
    _, _, pct_u = camino(du, pu)
    ok(R, 'modelo_camino_99_con_saldo', pct_u == 99 and K.pct(300000, 1000) == 99, [pct_u, K.pct(300000, 1000)])
    pg = await N.abrir(K.estado('es', 'light', du, 1000, pu), 390, caso='k10-camino')
    I = await K.I18N(pg, 'es')
    await K.tab(pg, 'progress')
    fila_u = await pg.evaluate("()=>{const b=document.querySelector('#jarHero [data-action=way] .val');return b&&b.innerText}")
    await pg.click('#jarHero [data-action=way]'); await pg.wait_for_timeout(500)
    hoja_u = await pg.evaluate("()=>{const b=document.querySelector('#sheet p.body');return b&&b.innerText}")
    await K.tab(pg, 'debts')
    # v7.114 · spec 6bq.5b 1 (M1): Deudas solo en lista, sin carrusel; el «% pagado» de la deuda se lee en la tarjeta de muestra de «Color de {debt}» (K.pct_muestra)
    ok(R, 'camino_99_deudas_solo_lista_6bq5b', await pg.evaluate(K.SOLO_LISTA_JS))
    car_u = await K.pct_muestra(pg, 'u')
    lin_u = K.sin_tags(I['prog_paid'].replace('{paid}', K.money(300000)).replace('{total}', K.money(301000)).replace('{pct}', '99'))
    ok(R, 'camino_99_progreso', fila_u is not None and K.norm(fila_u) == I['way_pct'].replace('{pct}', '99'), fila_u)
    ok(R, 'camino_99_hoja', hoja_u is not None and K.norm(hoja_u) == lin_u, {'visto': hoja_u, 'esperado': lin_u})
    ok(R, 'camino_99_deudas', car_u is not None and '99' in car_u and '100' not in car_u, car_u)


async def c_porpagar(N, R):
    _datos()
    filas, pp, pg_ = por_pagar(INICIO_M, K.PAGO_C, [p for p in PAGOS_M if p['date'] >= '2026-10'])
    # a mano, desde 6bh.3: partes 20,001 / 20,001 / 30,001; A: máx(20,001 − 5,001, ⌈10,000.10 − 5,000.70⌉ = 5,000) = 15,000; B 20,001; C ✓ 30,001
    ok(R, 'modelo_porpagar', (pp, pg_, pp + pg_) == (35001, 35002, K.PAGO_C) and filas == {'a': (False, 15000), 'b': (False, 20001), 'k': (True, 30001)},
       [filas, pp, pg_])
    sin_filas, sin_pp, sin_pg = por_pagar(INICIO_M, K.PAGO_C, [])
    casos = [('medias', K.estado('es', 'light', DEUDAS_M, K.PAGO_C, PAGOS_M), 390, filas, pp, pg_),
             ('medias', K.estado('en', 'dark', DEUDAS_M, K.PAGO_C, PAGOS_M), 320, filas, pp, pg_),
             ('sin_pagos', K.estado('es', 'dark', INICIO_M, K.PAGO_C, []), 440, sin_filas, sin_pp, sin_pg)]
    for v, e, W, fl, epp, epg in casos:
        pg = await N.abrir(e, W, caso='k10-porpagar'); tg = f'{v}_{W}_{e["lang"]}_{e["theme"]}'
        I = await K.I18N(pg, e['lang'])
        await K.hoja(pg, 'shMonth()')
        x = await pg.evaluate("()=>{const h=document.getElementById('mpHero');if(!h)return null;return {lab:(h.querySelector('.mx-lab')||{}).innerText,big:(h.querySelector('.big')||{}).innerText,"
                              "sub:(h.querySelector('.hint')||{}).innerText,filas:[...document.querySelectorAll('#payList .mp-row')].map(r=>[r.dataset.id,r.classList.contains('done'),r.querySelector('.amt').innerText])}}")
        ok(R, f'por_pagar_{tg}', x and K.norm(x['lab']) == K.norm(I['mp_to_pay']) and K.norm(x['big']) == K.money(epp), {'visto': x and [x['lab'], x['big']], 'esperado': K.money(epp)})
        sub = f"{I['pa_paid']} {K.money(epg)}"
        ok(R, f'pagaste_{tg}', x and K.norm(x['sub']) == K.norm(sub), {'visto': x and x['sub'], 'esperado': sub})
        fv = {a: (b, K.norm(c_)) for a, b, c_ in (x['filas'] if x else [])}
        fe = {k_: (pag, K.money(mo)) for k_, (pag, mo) in fl.items()}
        ok(R, f'filas_{tg}', fv == fe, {'visto': fv, 'esperado': fe})
        await K.texto_limpio(pg, R, 'pagos_del_mes')


async def c_historial(N, R):
    _datos()
    ho = K.horas_de_pagos(PAGOS_HX, 900000, 173)
    orden = sorted(range(len(PAGOS_HX)), key=lambda i: (PAGOS_HX[i]['date'], i), reverse=True)
    nombres = {d['id']: d['name'] for d in DEUDAS_HX}
    T = sum(K.colones_redondo(K.c(p['total'])) for p in PAGOS_HX)
    KK = sum(K.colones_redondo(capital(p)) for p in PAGOS_HX)
    H = sum(ho.values())
    ok(R, 'modelo_redondea_cada_pago', T != K.colones_redondo(sum(K.c(p['total']) for p in PAGOS_HX)), T)   # el caso distingue redondear una vez
    for lang, tema, W in (('es', 'light', 320), ('en', 'dark', 440), ('es', 'dark', 390)):
        pg = await N.abrir(K.estado(lang, tema, DEUDAS_HX, payments=PAGOS_HX), W, caso='k10-historial'); tg = f'{W}_{lang}_{tema}'
        I = await K.I18N(pg, lang)
        await K.tab(pg, 'progress')
        fr = await pg.evaluate("()=>{const b=document.querySelector('#paysRow [data-action=pays]');if(!b)return null;return {lab:b.querySelector('.dl').innerText,val:(b.querySelector('.val')||{}).innerText}}")
        ok(R, f'fila_progreso_{tg}', fr and K.norm(fr['lab']) == K.norm(I['history']) and K.norm(fr['val']) == str(len(PAGOS_HX)),
           {'visto': fr, 'esperado': len(PAGOS_HX)})
        await K.texto_limpio(pg, R, 'progreso')
        await pg.click('#paysRow [data-action=pays]'); await pg.wait_for_timeout(500)
        x = await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const h=document.getElementById('paysHero');"
                              "return {T:h&&h.querySelector('.big').innerText,keys:[...s.querySelectorAll('.mx-key')].map(k=>[k.querySelector('span').innerText,k.querySelector('strong').innerText]),"
                              "runs:[...s.querySelectorAll('.mx-runs .runway')].map(r=>[r.querySelector('span').innerText,r.querySelector('strong').innerText]),"
                              "filas:[...s.querySelectorAll('#paysList .row-btn')].map(r=>{const n=r.querySelector('.name'),a=r.querySelector('.amt').cloneNode(true),sm=a.querySelector('small'),h=sm?sm.innerText:'';"
                              "if(sm)sm.remove();return {id:r.dataset.p,nombre:n.childNodes[0].textContent,fecha:(n.querySelector('small')||{}).innerText,monto:a.textContent,h}})}}")
        if not x:
            ok(R, f'hoja_abre_{tg}', False, None); continue
        ok(R, f'hoja_total_{tg}', K.norm(x['T']) == '₡' + f'{T:,}', {'visto': x['T'], 'esperado': T})
        ke = [[K.norm(I['dh_principal']), '₡' + f'{KK:,}'], [K.norm(I['dh_cost_ins']), '₡' + f'{T - KK:,}']]
        ok(R, f'hoja_bajo_e_intereses_{tg}', [[K.norm(a), K.norm(b)] for a, b in x['keys']] == ke, {'visto': x['keys'], 'esperado': ke})
        re_ = [[K.norm(I['dh_hours']), f'{H:,} h'], [K.norm(I['pay_count']), str(len(PAGOS_HX))]]
        ok(R, f'hoja_horas_y_pagos_{tg}', [[K.norm(a), K.norm(b)] for a, b in x['runs']] == re_, {'visto': x['runs'], 'esperado': re_})
        ok(R, f'hoja_orden_{tg}', [f['id'] for f in x['filas']] == [PAGOS_HX[i]['id'] for i in orden], [f['id'] for f in x['filas']])
        vistas = {f['id']: f for f in x['filas']}
        for i in orden:
            p = PAGOS_HX[i]; f = vistas.get(p['id']); pid = p['id']
            nom = nombres.get(p['debt']) or p.get('name') or I['dh_gone_name']
            ok(R, f'nombre_{pid}_{tg}', f and K.norm(f['nombre']) == nom, {'visto': f and f['nombre'], 'esperado': nom})
            ok(R, f'fecha_{pid}_{tg}', f and K.norm(f['fecha']) == fecha_palabras(p['date'], I), {'visto': f and f['fecha'], 'esperado': fecha_palabras(p['date'], I)})
            ok(R, f'monto_{pid}_{tg}', f and K.norm(f['monto']) == K.money(p['total']), {'visto': f and f['monto'], 'esperado': K.money(p['total'])})
            ok(R, f'horas_{pid}_{tg}', f and K.norm(f['h']) == f'{ho[pid]:,} h', {'visto': f and f['h'], 'esperado': ho[pid]})
        await K.texto_limpio(pg, R, 'hoja_historial')


def ok(R, k, cond, info=None):
    K.ok(R, k, cond, info)


CASOS = [('k10-siguiente', c_siguiente), ('k10-camino', c_camino), ('k10-porpagar', c_porpagar), ('k10-historial', c_historial)]
