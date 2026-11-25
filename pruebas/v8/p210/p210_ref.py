# p210_ref.py · Referencia aparte de P210 (spec 6v8.78 v2.1, APROBADA por Wil el 24 nov a las 4:04 p. m. de Costa Rica; punto 9 «Guardar lo que
# alcanza», 4:12 p. m.; rama lni42k en 5a7cc462).
# La escribió Revisión el 24 nov 2026 desde el texto del spec, sin leer el código de la app (ni payInt, ni payRec, ni payConfirm, ni extraParts).
# Versión 3 (24 nov, con el spec v2): la base del mes cuenta los pagos sin `mes` hasta el MES de hoy (punto 8); lo que el capital pasa del
# saldo va en `red` si es menos de ₡1 y en el interés si es ₡1 o más (punto 10, 6bh.3 b, v7.25); un pago o una parte menor que la póliza
# que falta se guarda entero como póliza (punto 9, la regla que eligió Wil; `poliza_corta='pay_bad'` es la opción que no eligió, «No dejar anotar»); «De otro lado» guarda la parte
# hasta el saldo (punto 10); las cajitas de un pago con `red` lo cuentan con el capital (punto 2 y 6bh.3 b B4).
# Versión 4 (24 nov, con el spec v2.1): el punto 4 a decide «se pasa» como «Ya pagué»: tarjeta o préstamo, con ₡1 o más de lo que necesita;
# compra a cuotas, con más que cuoTop (6bh.3 b). «De otro lado» sigue con el saldo + ₡0,50. Los mismos números en dólares (v2.1).
# Versión 5 (24 nov, con 5a7cc462): la cuenta no cambia. El punto 9 pasa de propuesta a regla; el valor 'propuesta' se llama 'regla'.
# Reglas que usa, todas del spec en b462b197:
#   6v8.78 puntos 1 a 10; U2 reglas 1 a 3, 6 y 9 (interés de «Ya pagué», «Deshacer»); 8e.4 (la póliza que falta este mes);
#   6bo.7 regla 3 (la base del mes con `mesDe`); 6aa.1 y 6aa.2 (cómo se reparte hoy); 6y.2 (`cero`, DEUDA_EN_CERO = 1);
#   6bh.3 b (`red`); 6t.4, 6t.5 puntos 2 a 4, 6t.7 (la pregunta «¿Pagaste todo?»); C4 y 6bh.6 (el mínimo que se cobra); 6n.10 d (las cajitas).
# Lo que NO modela (se le pasa como dato): el orden de wiOrder(), la parte del plan de cada deuda este mes (monthPayments) y las horas.
# Tampoco arma el campo `mes` de un pago nuevo (la pregunta «¿De cuál {mes} es este pago?» de 6t.2 b): los pagos nuevos van al mes de su fecha.
# Montos en float como JavaScript (IEEE 754); redondeos como Math.round: piso(x + 0,5).
import math

DEUDA_EN_CERO = 1          # 6t.7 punto 6 y 6y.2: menos de ₡1 (o $1) es cero
TOLERANCIA = 0.5           # 6aa.1 punto 1 y 6aa.2: ₡0,50; US$0.50 en dólares (6v8.78 v2.1 punto 4 a: los mismos números)
RED_TOPE = 1               # 6bh.3 b: lo que pasa del saldo, si es menos de ₡1, es redondeo (`red`); si es ₡1 o más, interés (v7.25). US$1 en dólares (v2.1)

def jsround(x): return math.floor(x + 0.5)
def cents(x): return math.floor(x * 100 + 0.5) / 100
def arriba(x): return math.ceil(x - 0.005)   # C4 y 6bh.6: hacia arriba a la unidad, `ceil(x − 0.005)`
def a_unidad(x, mon):      # U2 regla 1: colones al colón entero; las demás monedas al céntimo
    return jsround(x) if mon == '₡' else cents(x)
def okdate(v, hoy):        # U2 regla 1 (spec l. 165 y 1569): fecha vacía o futura = hoy
    return v if (v and len(v) == 10 and v <= hoy) else hoy
def mes_de(p):             # 6bo.7: `mesDe` = el campo `mes` si lo tiene; si no, el mes de la fecha
    return p.get('mes') or p['date'][:7]
def capital(p):            # `principalOf` = lo que bajó el saldo: total − interés − póliza − redondeo (6bh.3 b), sin bajar de 0
    return max(0, cents(p['total'] - p.get('interest', 0) - p.get('ins', 0) - (p.get('red') or 0)))
def regulares(d, pagos):   # pagos normales (no «extra») de esa deuda
    return [p for p in pagos if p['debt'] == d['id'] and not p.get('extra')]

def cuenta_en_base(p, ym, hoy, variante):
    """¿El capital de p vuelve al saldo de inicio del mes ym?
    'v2' (la de la referencia, 6v8.78 v2 punto 8): los pagos normales con `mes` igual o posterior a ym, y los que no tienen `mes`
          con fecha desde el día 1 de ym hasta el MES de hoy (un pago sin `mes` de un mes después del de hoy no cuenta: A6).
    '6bo.7': 6bo.7 regla 3 al pie de la letra (mesDe igual a ym, más los que tienen `mes` posterior). En el ejemplo 2 de U2 da ₡21,600;
          el punto 8 dice que esa lectura no es la del código y no la toma."""
    if mes_de(p) == ym:
        return True
    if p.get('mes'):
        return p['mes'] > ym
    return variante == 'v2' and ym < p['date'][:7] <= hoy[:7]

def base_mes(d, pagos, ym, hoy, variante='v2'):
    cap = sum(capital(p) for p in regulares(d, pagos) if cuenta_en_base(p, ym, hoy, variante))
    return cents(d['balance'] + cap)

def pendientes(d, pagos, fecha, hoy, mon, variante='v2'):
    """Lo que trae «Ya pagué» sin tocar: (interés del mes, interés que falta, póliza que falta)."""
    ym = okdate(fecha, hoy)[:7]
    if d['type'] == 'cuotas':                      # U2 regla 6: compra a cuotas, sin campo
        return 0, 0, 0
    im = a_unidad(base_mes(d, pagos, ym, hoy, variante) * d['apr'] / 1200, mon)
    del_mes = [p for p in regulares(d, pagos) if mes_de(p) == ym]
    ip = max(0, cents(im - sum(p.get('interest', 0) for p in del_mes)))   # U2 regla 2
    pp = 0
    if d['type'] == 'loan':                        # 8e.4: sin pagos en el mes, la póliza tal cual (sin redondear); si no, la que falta
        pp = d.get('ins', 0) if not del_mes else max(0, d.get('ins', 0) - sum(p.get('ins', 0) for p in del_mes))
    return im, ip, pp

def pago_del_mes(d, pagos, monto, fecha, hoy, mon, variante='v2', poliza_corta='regla'):
    """Un pago como «Ya pagué» sin tocar los campos (6v8.78 puntos 1, 9 y 10; U2 regla 3; 6bh.3 b).
    poliza_corta: 'regla' (punto 9, «Guardar lo que alcanza»: menos que la póliza que falta → todo es póliza) o 'pay_bad' (la opción que Wil no eligió, «No dejar anotar»: no se anota).
    Devuelve el pago que se guarda, el capital, lo que dicen las cajitas («baja») y el saldo que queda; o el motivo si no se guarda."""
    f = okdate(fecha, hoy)
    im, ip, pp = pendientes(d, pagos, f, hoy, mon, variante)
    total = cents(monto)
    if total < pp - 0.005:                         # punto 9
        if poliza_corta == 'pay_bad':              # 6n.10 e: «Anotar el pago» no anota
            return {'guarda': False, 'motivo': 'pay_bad: el monto no cubre la póliza que falta'}
        pago = {'debt': d['id'], 'date': f, 'total': total, 'interest': 0, 'ins': total}
        return {'guarda': True, 'pago': pago, 'capital': 0, 'baja': 0, 'saldo': d['balance'], 'interes_mes': im, 'interes_campo': 0}
    disp = cents(total - pp)
    interes = 0 if disp <= 0.005 else min(ip, disp)   # U2 regla 3: tabla de cinco filas
    cap = max(0, cents(disp - interes))
    pago = {'debt': d['id'], 'date': f, 'total': total, 'interest': interes, 'ins': pp}
    if cap > d['balance']:                         # punto 10: lo que el capital pasa del saldo
        exceso = cents(cap - d['balance'])
        if exceso < RED_TOPE:
            pago['red'] = exceso                   # 6bh.3 b (y B1 para tarjetas y préstamos)
        else:
            pago['interest'] = cents(interes + exceso)   # v7.25
        cap = d['balance']
    saldo = cents(d['balance'] - cap)
    if 0 < saldo < DEUDA_EN_CERO:                  # 6y.2
        pago['cero'] = saldo; saldo = 0
    baja = cents(cap + (pago.get('red') or 0))     # punto 2 («monto − interés − póliza») y 6bh.3 b B4: la cajita lleva el redondeo
    return {'guarda': True, 'pago': pago, 'capital': cap, 'baja': baja, 'saldo': saldo, 'interes_mes': im, 'interes_campo': interes}

def deshacer(saldo_despues, pago):
    """U2 regla 9, 6y.2 y 6bh.3 b: «Deshacer» devuelve el saldo con lo que bajó (principalOf, sin el redondeo) más `cero`."""
    return cents(saldo_despues + capital(pago) + (pago.get('cero') or 0))

def necesita(d, pagos, fecha, hoy, mon, del_mes=True, variante='v2'):
    """Cuánto hay que anotarle a una deuda para dejarla en 0 (punto 4): con «del mes», saldo + interés que falta + póliza que falta
    (una compra a cuotas: su saldo, porque pendientes() da 0 y 0); con «De otro lado», el saldo (6aa.2)."""
    if not del_mes:
        return cents(d['balance'])
    im, ip, pp = pendientes(d, pagos, fecha, hoy, mon, variante)
    return cents(d['balance'] + ip + pp)

def cuo_top(saldo):
    """6bh.3 b (`cuoTop`): «Ya pagué» acepta en una compra a cuotas hasta el saldo hacia arriba al colón, o el saldo + ₡0,50 si eso es más."""
    return max(math.ceil(cents(saldo) - 1e-9), saldo + TOLERANCIA)

def se_pasa_de(d, nec, m, mon='₡'):
    """Punto 4 a (v2.1), con «del mes»: se pasa cuando «Ya pagué» no se tragaría lo de más como redondeo.
    Tarjeta o préstamo: si el monto pasa lo que necesita por ₡1 o más (DEUDA_EN_CERO); con menos, un solo pago y los céntimos en `red`.
    Compra a cuotas: si el monto es mayor que cuoTop. Los mismos números en dólares (mon no cambia nada; está para el mutante X30).
    El tope de «se pasa de todo» (punto 4 c) no cambia."""
    if d['type'] == 'cuotas':
        return m > cuo_top(nec) + 1e-9
    return m - nec >= DEUDA_EN_CERO - 1e-9

def repartir(deudas, pagos, elegida, campo, orden, monto, fecha, hoy, mon, del_mes=True, interes_primero=True, variante='v2',
             poliza_corta='regla'):
    """6aa.1 y 6aa.2 con 6v8.78 punto 4. deudas: {id: deuda}; orden: los ids en el orden de wiOrder().
    del_mes=False es «De otro lado» (hoy). interes_primero=False es el mutante «reparto sin el interés» (del mes, pero repartiendo por saldo).
    Devuelve {'guarda', 'se_pasa', 'partes': [...], 'sobra'} o el motivo de no guardar."""
    f = okdate(fecha, hoy)
    vivas = [i for i in orden if deudas[i]['balance'] >= DEUDA_EN_CERO and i not in (elegida, campo)]
    cola = [elegida] + ([campo] if campo and campo != elegida else []) + vivas
    nec = {i: necesita(deudas[i], pagos, f, hoy, mon, del_mes and interes_primero, variante) for i in cola}
    m = cents(monto)
    if del_mes:
        se_pasa = se_pasa_de(deudas[elegida], nec[elegida], m, mon)  # punto 4 a (v2.1): como «Ya pagué»
    else:
        se_pasa = m > nec[elegida] + TOLERANCIA + 1e-9               # «De otro lado», como hoy: el saldo + ₡0,50 (6aa.1 punto 1)
    if not se_pasa:                                                  # un solo pago
        parte = m if del_mes else min(m, nec[elegida])               # «De otro lado»: hasta el saldo (punto 10); «del mes»: entero (payRec)
        cola, partes_fijas = [elegida], {elegida: parte}
    else:
        total_todo = cents(sum(nec[i] for i in cola))                # punto 4 c
        if m > total_todo + TOLERANCIA + 1e-9:
            return {'guarda': False, 'se_pasa': True, 'motivo': 'extra_over_all / extra_over_one', 'tope': total_todo}
        partes_fijas = {}
    partes, resto = [], m
    for i in cola:
        if resto <= 0.005:                         # 6aa.2: «hasta que no quede nada»
            break
        parte = partes_fijas.get(i, cents(min(resto, nec[i])))   # 6aa.2 y punto 4 b: hasta lo que necesita; puede ser de céntimos
        if parte <= 0.005:                         # una deuda que no necesita nada no recibe una parte de 0 (6aa.3)
            continue
        d = deudas[i]
        if del_mes:
            r = pago_del_mes(d, pagos, parte, f, hoy, mon, variante, poliza_corta)
            if not r['guarda']:
                return {'guarda': False, 'se_pasa': se_pasa, 'motivo': f'parte de {i}: ' + r['motivo'], 'partes': partes}
            p = r['pago']
            partes.append({'deuda': i, 'total': parte, 'interest': p['interest'], 'ins': p['ins'], 'red': p.get('red'),
                           'capital': r['capital'], 'baja': r['baja'], 'saldo': r['saldo'], 'cero': p.get('cero')})
        else:                                      # 6aa.2: pago extra, intereses 0, póliza 0
            saldo = cents(d['balance'] - parte); cero = None
            if 0 < saldo < DEUDA_EN_CERO: cero, saldo = saldo, 0
            partes.append({'deuda': i, 'total': parte, 'interest': 0, 'ins': 0, 'red': None, 'capital': parte,
                           'baja': min(parte, d['balance']), 'saldo': saldo, 'cero': cero, 'extra': True})
        resto = cents(resto - parte)
    return {'guarda': True, 'se_pasa': se_pasa, 'partes': partes, 'sobra': resto, 'reparte': len(partes) > 1}   # sobra ≤ ₡0,50: no se anota (6aa.2)

def due_min(d, pagos, hoy, mon, variante='v2'):
    """C4, 6bh.6 y 6t.5 punto 3: el mínimo que se cobra, medido con el saldo de inicio del mes de hoy, hacia arriba con ceil(x − 0,005)."""
    ym = hoy[:7]
    inicio = base_mes(d, pagos, ym, hoy, variante)
    im = a_unidad(inicio * d['apr'] / 1200, mon) if d['type'] != 'cuotas' else 0
    debe = inicio + im + (d.get('ins', 0) if d['type'] == 'loan' else 0)
    return min(arriba(d['min']), arriba(debe))

def sale_pregunta(d, pagos, pago, saldo_despues, parte_plan, hoy, mon, reparte=False, variante='v2'):
    """6v8.78 punto 3 con 6t.4 y 6t.5: ¿sale «¿Pagaste todo lo de {nombre} este mes?» después de «Anotar el pago»?
    parte_plan es la parte de esa deuda este mes (monthPayments), que esta referencia no calcula."""
    if reparte or pago.get('extra'):              # punto 4 e: con reparto no sale; «De otro lado» no sale
        return False
    if mes_de(pago) != hoy[:7]:                   # 6t.5 punto 4 y 6v8.78 punto 5
        return False
    if saldo_despues < DEUDA_EN_CERO:             # 6t.7 punto 6
        return False
    pagado = sum(p['total'] for p in regulares(d, pagos) if mes_de(p) == hoy[:7]) + pago['total']
    if parte_plan - pagado < 1:                   # «sigue pendiente este mes por ₡1 o más»
        return False
    return pagado >= due_min(d, pagos, hoy, mon, variante)
