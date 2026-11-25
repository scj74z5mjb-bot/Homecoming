#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ref_h9.py · Referencia aparte de ¿Y si…? › «Me entra más» (spec 6bu.22, commit 806fc426).

Escrita solo desde el spec y el anexo H9. No lee ni corre el código de la app.

    python3 -I ref_h9.py              autoprueba; termina con «X de Y» y sale con 1 si algo falla
    python3 -I ref_h9.py --casos      escribe casos.json en esta misma carpeta
    python3 -I ref_h9.py --mutantes   corre cada mutante (REF_H9_MUTANTE=n) y dice si la autoprueba falla

La función que importa es me_entra_mas(estado, porcentaje, idioma).
El motor (sim y sus ayudantes) está copiado tal cual de mathcheck.py: ver el bloque marcado abajo.
"""
import copy
import hashlib
import json
import math
import os
import random
import re
import subprocess
import sys

# --- COPIA: mathcheck.py, commit 356de614, renglones 7 a 73 (tal cual, sin tocar) ---
def cents(x): return math.floor(x*100+0.5)/100
def rank(ds,method):
    idx=[i for i,d in enumerate(ds) if d['balance']>.005]
    # spec 6l (D1 = no): una compra a cuotas (type 'cuotas') va de última mientras haya otra deuda con interés; si solo quedan cuotas, manda el orden normal (la más chica)
    hot=any(ds[i]['apr']>0 for i in idx)
    # spec 6l Q (decidido 5 oct, «dale a todo»): lo de más nunca va a «Faltan de anotar» (la deuda de la bienvenida, onb) mientras quede una deuda tuya;
    # va antes a tus compras a cuotas, aunque «Faltan de anotar» cobre intereses. Ella recibe solo su pago (el mínimo de la vuelta de arriba)
    c=lambda i: 2 if ds[i].get('onb') is True else (1 if hot and ds[i].get('type')=='cuotas' else 0)
    if method=='avalanche': return sorted(idx,key=lambda i:(c(i),-ds[i]['apr'],ds[i]['balance']))
    return sorted(idx,key=lambda i:(c(i),ds[i]['balance']))
def rank_x(ds,method):
    # spec 6l S (8, P2 b, Wilmer 6 oct, v7.59) · el reparto de lo de más nunca incluye una compra a cuotas (type 'cuotas'): si solo quedan compras a cuotas, lo de más queda libre.
    # rank (arriba) sigue ordenando para decir cuál va primera; solo el reparto las deja fuera. «Faltan de anotar» sigue de última (6l Q)
    return [i for i in rank(ds,method) if ds[i].get('type')!='cuotas']
def est_interest(balance,apr,cur):
    """6l U2 regla 1 · el interés del mes que trae «Ya pagué»: saldo × tasa ÷ 1200 a la unidad que se muestra. Colones: al colón con floor(x+0.5) (Math.round de la app; NO el round() de Python, que
    redondea las mitades al par: round(1234.5)=1234 y la app da 1235); toda otra moneda: al céntimo con cents(), el de arriba (US$2.675 → 2.68, no 2.67)."""
    x=balance*apr/1200
    return math.floor(x+0.5) if cur=='₡' else cents(x)
def due_min(d):
    """Lo que el banco puede cobrar este mes (6e5 B): el mínimo, o lo que se debe si es menos."""
    if d['balance']<=.005: return 0
    return math.ceil(min(d['min'],d['ins']+cents(d['balance']+cents(max(d['balance'],0)*d['apr']/1200)))-.005)   # colones enteros, hacia arriba
def sim(debts,budget,method,one_time=0,seq=None,hits=None):
    """Reglas del spec §3 y 6e5, escritas aparte del código de la app.
    Devuelve (ok, meses, intereses, payoff, short, alloc_mes1, target_mes1)."""
    ds=[dict(d) for d in debts]; interest=0; payoff={}; alloc=[0]*len(ds); target=None
    if sum(d['balance'] for d in ds)<=.005: return (True,0,0,payoff,False,alloc,None)
    budget=cents(budget)
    if budget < cents(sum(due_min(d) for d in ds))-.005:   # pago bajo los mínimos (lo que se puede cobrar): no se simula
        return (False,None,0,payoff,True,None,None)
    carry=0
    for month in range(1,1201):
        opening=sum(d['balance'] for d in ds)
        for d in ds:
            it=cents(max(d['balance'],0)*d['apr']/1200); d['balance']=cents(d['balance']+it); interest=cents(interest+it)
        pot=cents(budget+(one_time if month==1 else 0)+carry); full=pot>=budget-.005; carry=0
        if pot<0: carry=pot; pot=0                      # el gasto que no alcanza sigue el mes siguiente
        for i,d in enumerate(ds):
            if d['balance']>.005 and d['ins']>0:
                f=cents(min(d['ins'],pot)); pot=cents(pot-f)
                if month==1: alloc[i]=cents(alloc[i]+f)
        for i,d in enumerate(ds):
            p=cents(min(d['balance'],max(0,d['min']-d['ins']),pot)); d['balance']=cents(d['balance']-p); pot=cents(pot-p)
            if month==1: alloc[i]=cents(alloc[i]+p)
        order=rank_x(ds,method); hit=[]
        if month==1: target=order[0] if order else None
        for i in order:
            if pot<=.005: break
            p=cents(min(pot,ds[i]['balance'])); ds[i]['balance']=cents(ds[i]['balance']-p); pot=cents(pot-p)
            if seq is not None and p>.005 and i not in seq: seq.append(i)   # 6l · orden de ataque (el paso 4 lo compara)
            if p>.005: hit.append(i)
            if month==1: alloc[i]=cents(alloc[i]+p)
        if month==1 and one_time>0:   # v7.61 · spec 17b (p10 A): lo que sobra de un pago de una sola vez, después de las que reciben lo de más, va a las compras a cuotas, en el orden de rank con los saldos de hoy
            one=cents(min(pot,one_time))
            for i in [j for j in rank(debts,method) if debts[j].get('type')=='cuotas']:
                if one<=.005: break
                p=cents(min(one,ds[i]['balance'])); ds[i]['balance']=cents(ds[i]['balance']-p); one=cents(one-p); pot=cents(pot-p)
                if p>.005: hit.append(i)
                if month==1: alloc[i]=cents(alloc[i]+p)
        if hits is not None: hits.append(hit)   # 6l · mes a mes, a qué deudas les llega plata de más (el paso 4 ve dónde se separan los caminos)
        for d in ds:
            if d['balance']<=.005 and d['id'] not in payoff: payoff[d['id']]=month
        bal=cents(sum(max(d['balance'],0) for d in ds))
        if bal<=.005: return (True,month,interest,payoff,False,alloc,target)
        if full and carry==0 and month>2 and bal>=opening-.005: return (False,None,interest,payoff,False,alloc,target)
    return (False,None,interest,payoff,False,alloc,target)
# --- FIN DE LA COPIA ---
MD5_COPIA = '31f5a71237a0e072ee5176c25a406116'   # md5 de los renglones 7 a 73 de mathcheck.py (356de614), con su salto de línea final

# ---------------------------------------------------------------------------
# De aquí para abajo, todo es de esta referencia, escrito desde el spec.
# Los «l. N» son renglones del spec en el commit 806fc426 (hasta l. 7666, iguales a los de 356de614).
# ---------------------------------------------------------------------------

MUTANTE = os.environ.get('REF_H9_MUTANTE', '').strip()
MUTANTES = {
    '1': 'simula con amt/2, la regla vieja',
    '2': 'M con el round() de Python (mitades al par)',
    '3': 'plan = M - floor(M/2)',
    '4': 'n sin max(0, ...)',
    '5': '«Terminás antes» también con n = 0',
    '6': 'wi_same también con n > 0',
    '7': '«1 meses»: wi_months también con n = 1',
    '8': 'el porcentaje leído como monto (num(): «12,125» = 12125)',
    '9': 'deja fuera el 100',
    '10': 'M con floor (corta los decimales)',
    '11': 'el aviso del porcentaje antes que wi_short',
    '12': 'wi_no_plan solo con !R.ok (el plan de hoy que no termina no cuenta)',
    '13': 'sin «Terminás después»: wiSame() cuando el plan termina más tarde',
}
SEMILLA = 356
HOY = '2026-11-13'   # el de casos_entrada.json; esta referencia no lo usa (simulate no mira la fecha)

# Textos que da el spec. None = el spec no escribe el texto: es el del diccionario, sin cambio (P4, l. 7672),
# y se compara la clave y el número.
TEXTOS = {
    # T3, l. 2672
    'wi_more': {'es': 'Más al mes', 'en': 'More a month'},
    'wi_plan': {'es': 'Va al plan', 'en': 'Goes to the plan'},
    'wi_yours': {'es': 'Para vos', 'en': 'For you'},
    'wi_sooner': {'es': 'Terminás antes', 'en': 'You finish sooner'},
    'wi_later': {'es': 'Terminás después', 'en': 'You finish later'},
    'wi_same': {'es': 'El mes en que terminás todo no cambia.',
                'en': 'The month you finish everything stays the same.'},
    # 6bd.1, l. 5212
    'wi_no_plan': {'es': 'Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago.',
                   'en': "With your current payment, the debt won't start going down. You need to raise your payment first."},
    # tabla de claves nuevas de 6bu, l. 7258
    'wi_raise_hint': {'es': 'Escribí un porcentaje entre 1 y 100.', 'en': 'Enter a percentage from 1 to 100.'},
    # el texto no está escrito en el spec (l. 2593 lo corta); es el del diccionario (P4, l. 7672)
    'wi_short': {'es': None, 'en': None},
    # T5, «Meses», l. 2678: en español «1 mes» y «{n} meses»; en inglés, los del diccionario (P4, l. 7672)
    'month_one': {'es': '1 mes', 'en': None},
    'wi_months': {'es': '{n} meses', 'en': None},
}


def js_round(x):
    """Math.round de JavaScript: el entero más cercano; las mitades van hacia +infinito.
    No es el round() de Python, que manda las mitades al par (round(0.5) = 0; Math.round(0.5) = 1)."""
    f = math.floor(x)
    return int(f + 1) if x - f >= 0.5 else int(f)


def money(x, cur):
    """money(): «₡» o «$» y comas de miles, sin decimales, igual en los dos idiomas (l. 58, 879, 883, 4320)."""
    n = js_round(x)
    if n < 0:
        raise ValueError('esta referencia no muestra montos negativos')
    return cur + format(n, ',')


_PCT = re.compile(r'[0-9]+(?:[.,][0-9]*)?|[.,][0-9]+')


def _como_monto(s):
    """Solo para el mutante 8: lo lee como un monto (un separador con 3 cifras detrás es de miles, P8 b)."""
    if not re.fullmatch(r'[0-9.,]+', s) or not re.search(r'[0-9]', s):
        return None
    partes = re.split(r'[.,]', s)
    if len(partes) == 2 and len(partes[1]) != 3:
        return float(partes[0] + '.' + (partes[1] or '0'))
    return float(''.join(partes))


def leer_pct(valor):
    """6bu.22, «Cómo se lee» (l. 7651 a 7662). Devuelve el porcentaje o None si no se entiende o queda fuera de 1 a 100."""
    if isinstance(valor, bool):
        return None
    if isinstance(valor, (int, float)):
        p = float(valor)
    else:
        s = ''.join(str(valor).split())       # 1. sin espacios
        if s.endswith('%'):                    # 1. un «%» al final
            s = s[:-1]
        if MUTANTE == '8':
            p = _como_monto(s)
        else:
            if not _PCT.fullmatch(s):          # 2. cifras con un separador como mucho, coma o punto
                return None
            p = float(s.replace(',', '.'))     # 2. ese separador es el decimal
        if p is None:
            return None
    if not math.isfinite(p):
        return None
    dentro = (1 <= p < 100) if MUTANTE == '9' else (1 <= p <= 100)   # l. 7649: de 1 a 100, los dos incluidos
    return p if dentro else None


def redondear_M(amt):
    """M = Math.round(amt), el número de «Más al mes» (l. 7664)."""
    if MUTANTE == '2':
        return int(round(amt))
    if MUTANTE == '10':
        return int(math.floor(amt))
    return js_round(amt)


def repartir(M):
    """l. 7664: «Va al plan» = floor(M/2); «Para vos» = M - floor(M/2). Unidades enteras; suman M."""
    plan = M - M // 2 if MUTANTE == '3' else M // 2
    return plan, M - plan


def meses_cajita(n, idioma):
    """T5, «Meses» (l. 2678): «1 mes» (month_one) con 1, «{n} meses» (wi_months) con 2 o más."""
    clave = 'month_one' if (n == 1 and MUTANTE != '7') else 'wi_months'
    t = TEXTOS[clave][idioma]
    return {'clave': clave, 'n': n, 'texto': None if t is None else t.replace('{n}', str(n))}


def simular(debts, budget, method):
    """simulate(debts, budget, method) con el motor copiado (sim). Solo lo que usa «Me entra más»."""
    ok, meses, _int, _payoff, corto, _alloc, _target = sim(debts, budget, method)
    return {'termina': bool(ok), 'meses': meses, 'corto': bool(corto)}


def me_entra_mas(estado, porcentaje, idioma, regla='plan'):
    """¿Y si…? › «Me entra más» (6bu.22).

    estado: {'cur', 'salary', 'budget', 'method', 'debts'} (S.cur, S.salary, S.budget, S.method, S.debts).
    porcentaje: lo escrito en el campo (texto) o un número.
    idioma: 'es' o 'en'.
    regla: 'plan' (la de 6bu.22, l. 7666) o 'mitad' (la vieja, simulate con amt/2), para comparar.
    """
    assert idioma in ('es', 'en') and regla in ('plan', 'mitad')
    cur = estado.get('cur') or '₡'
    debts, budget, method, salary = estado['debts'], estado['budget'], estado['method'], estado['salary']
    hoy = simular(debts, budget, method)            # el plan de hoy: simulate(S.debts, S.budget, S.method)
    pct = leer_pct(porcentaje)
    r = {
        'idioma': idioma, 'moneda': cur, 'regla': regla,
        'porcentaje_escrito': porcentaje, 'porcentaje_leido': pct,
        'amt': None, 'M': None, 'plan': None, 'tuyo': None,
        'sumado_al_pago': None, 'pago_simulado': None,
        'meses_plan_hoy': hoy['meses'], 'plan_hoy_termina': hoy['termina'], 'plan_hoy_corto': hoy['corto'],
        'meses_con_aumento': None, 'con_aumento_termina': None,
        'diferencia_meses': None, 'n': None, 'tarde': None,
        'resultado': None, 'mensaje': None,
        'cajitas': [],
        'sale_terminas_antes': False, 'terminas_antes': None,
        'sale_terminas_despues': False, 'terminas_despues': None,
        'sale_wi_same': False, 'wi_same': None,
        'sale_wi_no_plan': False,
        'v8': None,
    }
    if pct is not None:
        amt = salary * pct / 100                    # l. 7689: money(1450000*12.125/100), en ese orden
        M = redondear_M(amt)
        plan, tuyo = repartir(M)
        r.update(amt=amt, M=M, plan=plan, tuyo=tuyo)

    def solo(clave):
        r['resultado'] = clave
        r['mensaje'] = {'clave': clave, 'texto': TEXTOS[clave][idioma]}
        r['sale_wi_no_plan'] = clave == 'wi_no_plan'
        return r

    # l. 7621 y 7649: primero wi_short (habla del plan), después el aviso del campo
    if MUTANTE != '11' and hoy['corto']:
        return solo('wi_short')
    if pct is None:
        return solo('wi_raise_hint')
    if hoy['corto']:
        return solo('wi_short')

    sumado = amt / 2 if (regla == 'mitad' or MUTANTE == '1') else plan
    con = simular(debts, budget + sumado, method)    # l. 7666: simulate(S.debts, S.budget + plan, S.method)
    r.update(sumado_al_pago=sumado, pago_simulado=budget + sumado,
             meses_con_aumento=con['meses'], con_aumento_termina=con['termina'])
    # l. 7666 y P2 (l. 7670): tienen que terminar los dos (!P.ok || !R.ok); si no, solo wi_no_plan, en su caja (l. 7619)
    if not con['termina'] or (MUTANTE != '12' and not hoy['termina']):
        return solo('wi_no_plan')
    if not hoy['termina']:                          # solo con el mutante 12: la lectura vieja de esta referencia
        r['resultado'] = 'sin_regla'
        r['mensaje'] = {'clave': None, 'texto': None}
        return r

    dif = hoy['meses'] - con['meses']
    n = dif if MUTANTE == '4' else max(0, dif)                 # los meses de «Terminás antes»
    tarde = 0 if MUTANTE == '13' else max(0, con['meses'] - hoy['meses'])   # P1 (l. 7669): los de «Terminás después»
    r.update(diferencia_meses=dif, n=n, tarde=tarde)

    def cajita(clave, valor):
        return {'clave': clave, 'rotulo': TEXTOS[clave][idioma], 'valor': valor, 'texto': money(valor, cur)}

    caj = [cajita('wi_more', r['M']), cajita('wi_plan', r['plan']), cajita('wi_yours', r['tuyo'])]   # T5, l. 2691
    antes = n > 0 or (MUTANTE == '5' and n == 0)                                                      # «solo si > 0»
    if antes:
        tm = meses_cajita(n, idioma)
        caj.append({'clave': 'wi_sooner', 'rotulo': TEXTOS['wi_sooner'][idioma], 'valor': n,
                    'texto': tm['texto'], 'clave_del_texto': tm['clave']})
        r['sale_terminas_antes'] = True
        r['terminas_antes'] = tm
    despues = not antes and tarde > 0     # P1 (l. 7669): «Terminás después» con wiMo(R − P), en el lugar de «Terminás antes»
    if despues:
        tm = meses_cajita(tarde, idioma)
        caj.append({'clave': 'wi_later', 'rotulo': TEXTOS['wi_later'][idioma], 'valor': tarde,
                    'texto': tm['texto'], 'clave_del_texto': tm['clave']})
        r['sale_terminas_despues'] = True
        r['terminas_despues'] = tm
    same = (n == 0 and tarde == 0) or MUTANTE == '6'                 # «si son 0 meses» (T5); P1: wiSame() solo si R = P
    if same:
        r['sale_wi_same'] = True
        r['wi_same'] = {'clave': 'wi_same', 'texto': TEXTOS['wi_same'][idioma]}
    r['cajitas'] = caj
    r['resultado'] = 'cajitas'
    grande = 'wi_sooner' if antes else ('wi_later' if despues else caj[0]['clave'])                  # PASE fila 33, l. 5405
    r['v8'] = {'grande': grande, 'filas': [c['clave'] for c in caj if c['clave'] != grande],
               'abajo': ['wi_same'] if same else []}
    return r


def pantalla(r):
    """Lo que se ve, para comparar dos cuentas: resultado, mensaje, cajitas en orden, meses y wi_same."""
    return json.dumps({
        'resultado': r['resultado'],
        'mensaje': (r['mensaje'] or {}).get('clave'),
        'cajitas': [(c['clave'], c['texto'], c['valor']) for c in r['cajitas']],
        'terminas_antes': r['terminas_antes'],
        'terminas_despues': r['terminas_despues'],
        'wi_same': r['sale_wi_same'],
    }, ensure_ascii=False, sort_keys=True)


def meses_una_deuda(balance, apr, pago):
    """Cuenta aparte para una deuda sola sin póliza (C1 a C3, l. 1279 a 1281): interés al céntimo, después el pago."""
    b = cents(balance)
    pago = cents(pago)
    for mes in range(1, 1201):
        b = cents(b + cents(b * apr / 1200))
        b = cents(b - min(b, pago))
        if b <= .005:
            return mes
    return None


# ---------------------------------------------------------------------------
# Estados
# ---------------------------------------------------------------------------

# Los 4 de casos_entrada.json (solo entradas), copiados aquí para no leer otro archivo.
CASOS_DOLARES = [
    {'nombre': 'tarjeta', 'cur': '$', 'salary': 1700, 'pct': '1', 'budget': 150, 'method': 'snowball',
     'debts': [{'id': 'a', 'name': 'Tarjeta', 'type': 'card', 'balance': 2031, 'apr': 24, 'min': 90, 'due': 5, 'ins': 0}]},
    {'nombre': 'un_mes_mas', 'cur': '$', 'salary': 1443.19, 'pct': '4', 'budget': 238.4, 'method': 'snowball',
     'debts': [{'id': 'd0', 'name': 'D0', 'type': 'card', 'balance': 6900.44, 'apr': 6.82, 'min': 197.84, 'due': 14, 'ins': 0}]},
    {'nombre': 'dos_meses', 'cur': '$', 'salary': 710.67, 'pct': '1', 'budget': 75.16, 'method': 'avalanche',
     'debts': [{'id': 'd0', 'name': 'D0', 'type': 'loan', 'balance': 3839.24, 'apr': 19.25, 'min': 60.63, 'due': 27, 'ins': 0}]},
    {'nombre': 'plan_cero', 'cur': '$', 'salary': 50, 'pct': '1', 'budget': 10, 'method': 'snowball',
     'debts': [{'id': 'a', 'name': 'Tarjeta', 'type': 'card', 'balance': 1000, 'apr': 0, 'min': 10, 'due': 5, 'ins': 0}]},
]


def _sin_pct(c):
    return {k: copy.deepcopy(v) for k, v in c.items() if k not in ('nombre', 'pct')}


TARJETA = _sin_pct(CASOS_DOLARES[0])
# Para la tabla de 6bu.22 (salario ₡1,450,000, l. 7676): las cajitas no dependen de la deuda; esta la pone la referencia.
ESTADO_TABLA = {'cur': '₡', 'salary': 1450000, 'budget': 300000, 'method': 'snowball',
                'debts': [{'id': 'a', 'name': 'Tarjeta', 'type': 'card', 'balance': 3000000, 'apr': 36, 'min': 120000, 'due': 5, 'ins': 0}]}
# Pago bajo los mínimos: wi_short antes que todo (l. 7621, 7637, 7649).
ESTADO_CORTO = {'cur': '₡', 'salary': 600000, 'budget': 40000, 'method': 'snowball',
                'debts': [{'id': 'a', 'name': 'Tarjeta', 'type': 'card', 'balance': 1000000, 'apr': 24, 'min': 50000, 'due': 5, 'ins': 0}]}
# El interés (₡90,000) pasa al pago: con «1» los dos planes no terminan; con «5» el de hoy no termina y con el aumento sí (P2, l. 7670). Los dos: wi_no_plan.
ESTADO_SIN_PLAN = {'cur': '₡', 'salary': 500000, 'budget': 80000, 'method': 'snowball',
                   'debts': [{'id': 'a', 'name': 'Tarjeta', 'type': 'card', 'balance': 3000000, 'apr': 36, 'min': 80000, 'due': 5, 'ins': 0}]}
# Bola de nieve donde poner más plata hace terminar MÁS TARDE (la diferencia de meses da negativa). Los halló esta referencia buscando.
# P1 (l. 7669, decidió Wil el 21 nov, 18:30:48Z): sale «Terminás después» con los meses de más (₡ 21 → 22, $ 40 → 42).
ESTADO_MAS_TARDE_CRC = {'cur': '₡', 'salary': 1250000, 'budget': 712500, 'method': 'snowball', 'debts': [
    {'id': 'a', 'name': 'Tarjeta A', 'type': 'card', 'balance': 517000, 'apr': 24, 'min': 39000, 'due': 5, 'ins': 0},
    {'id': 'b', 'name': 'Préstamo B', 'type': 'loan', 'balance': 5991000, 'apr': 1, 'min': 36500, 'due': 12, 'ins': 0},
    {'id': 'c', 'name': 'Tarjeta C', 'type': 'card', 'balance': 6558000, 'apr': 36, 'min': 414500, 'due': 20, 'ins': 0}]}
ESTADO_MAS_TARDE_USD = {'cur': '$', 'salary': 1500, 'budget': 1009, 'method': 'snowball', 'debts': [
    {'id': 'a', 'name': 'Tarjeta A', 'type': 'card', 'balance': 1184, 'apr': 24, 'min': 28, 'due': 5, 'ins': 0},
    {'id': 'b', 'name': 'Préstamo B', 'type': 'loan', 'balance': 15312, 'apr': 2, 'min': 94, 'due': 12, 'ins': 0},
    {'id': 'c', 'name': 'Tarjeta C', 'type': 'card', 'balance': 16334, 'apr': 30, 'min': 652, 'due': 20, 'ins': 0}]}

# Reparto (l. 7674): M → (Va al plan, Para vos)
REPARTO = [('₡', 100001, 50000, 50001), ('₡', 175813, 87906, 87907), ('₡', 100003, 50001, 50002),
           ('₡', 181250, 90625, 90625), ('$', 101, 50, 51), ('$', 5, 2, 3), ('₡', 15002, 7501, 7501)]
# Tabla de 6bu.22 (l. 7678 a 7684 y l. 7689 a 7692): lo escrito → (M, plan, tuyo) o None = aviso
TABLA = [('12,125', 175813, 87906, 87907), ('12.125', 175813, 87906, 87907), ('100', 1450000, 725000, 725000),
         ('12,5', 181250, 90625, 90625), ('12.5', 181250, 90625, 90625), ('10 %', 145000, 72500, 72500),
         ('10%', 145000, 72500, 72500), ('1', 14500, 7250, 7250), ('10', 145000, 72500, 72500),
         ('150', None, None, None), ('100.5', None, None, None), ('0', None, None, None), ('0,5', None, None, None),
         ('', None, None, None), ('-5', None, None, None), ('1.000,5', None, None, None), ('diez', None, None, None),
         ('12,1,2', None, None, None), ('10 mil', None, None, None), ('1e2', None, None, None)]


def estado_al_azar(rnd):
    """Un estado en colones con cifras de Costa Rica: tarjetas hasta 36.48 %, préstamos con o sin póliza, compras a cuotas."""
    if rnd.random() < 0.4:
        salary = rnd.randint(250, 3500) * 1000
    else:
        salary = rnd.randint(250000, 3500000) + (rnd.randint(1, 99) / 100 if rnd.random() < 0.3 else 0)
    debts = []
    for j in range(rnd.randint(1, 4)):
        typ = rnd.choices(['card', 'loan', 'cuotas'], weights=[5, 4, 1])[0]
        ins = 0
        if typ == 'card':
            bal = rnd.randint(50, 4000) * 1000 + (rnd.randint(1, 99999) / 100 if rnd.random() < 0.2 else 0)
            apr = rnd.choice([18, 24, 30, 34.5, 36, 36.48, round(rnd.uniform(12, 36.48), 2)])
            mn = round(bal * rnd.uniform(0.025, 0.08))
        elif typ == 'loan':
            bal = rnd.randint(300, 15000) * 1000
            apr = round(rnd.uniform(8, 28), 2)
            mn = round(bal * (apr / 1200 + rnd.uniform(0.004, 0.03)))
            if rnd.random() < 0.5:
                ins = round(mn * rnd.uniform(0.02, 0.12))
        else:
            cuota = rnd.randint(10, 120) * 1000
            bal, apr, mn = cuota * rnd.randint(1, 24), 0, cuota
        debts.append({'id': 'd%d' % j, 'name': 'D%d' % j, 'type': typ, 'balance': bal, 'apr': apr,
                      'min': mn, 'due': rnd.randint(1, 28), 'ins': ins})
    smin = sum(due_min(d) for d in debts)
    budget = smin + rnd.choice([0, 0, rnd.randint(1, 50) * 1000, rnd.randint(50, 400) * 1000])
    pct = rnd.choice(['1', '2', '3', '5', '7', '10', '12,5', '12.5', '15', '20', '25', '30', '10 %',
                      str(rnd.randint(1, 30)), '%d,%d' % (rnd.randint(1, 29), rnd.randint(1, 99)),
                      '%d.%03d' % (rnd.randint(1, 29), rnd.randint(1, 999))])
    return {'cur': '₡', 'salary': salary, 'budget': budget, 'method': rnd.choice(['snowball', 'avalanche']),
            'debts': debts}, pct


def categoria(r):
    if r['resultado'] == 'cajitas':
        return 'antes' if r['sale_terminas_antes'] else ('despues' if r['sale_terminas_despues'] else 'igual')
    return r['resultado']


def controles(semilla=SEMILLA, cuantos=20, minimo=10000):
    """20 estados en colones, con semilla fija, para comparar la regla nueva (plan) con la vieja (amt/2).
    Se eligen por lo que muestra la regla nueva, con cupos, y solo si plan != amt/2 (si son iguales, el control no mide nada);
    nunca por si las dos reglas dan lo mismo.
    Se sortean siempre al menos `minimo` estados, aunque los 20 lleguen antes, para contar en todos cuántos mostraban
    otra cosa con la regla vieja. Devuelve los casos y esa cuenta."""
    rnd = random.Random(semilla)
    cupo = {'antes': 14, 'igual': 5, 'wi_no_plan': 1}
    tengo = {k: 0 for k in cupo}
    casos = []
    sorteo = {'estados': 0, 'distintos': 0, 'hoy_no_termina_con_aumento_si': 0, 'wi_short': 0, 'mas_tarde': 0,
              'plan_igual_a_la_mitad': 0, 'otro': 0, 'cupo_lleno': 0, 'ejemplos_distintos': []}
    while (len(casos) < cuantos or sorteo['estados'] < minimo) and sorteo['estados'] < 20000:
        e, pct = estado_al_azar(rnd)
        sorteo['estados'] += 1
        nuevo, viejo = me_entra_mas(e, pct, 'es', 'plan'), me_entra_mas(e, pct, 'es', 'mitad')
        if pantalla(nuevo) != pantalla(viejo):
            sorteo['distintos'] += 1
            if len(sorteo['ejemplos_distintos']) < 3:
                sorteo['ejemplos_distintos'].append({'estado': e, 'pct': pct})
        if nuevo['diferencia_meses'] is not None and nuevo['diferencia_meses'] < 0:
            sorteo['mas_tarde'] += 1                  # P1: no se deja fuera, se cuenta
        if nuevo['plan_hoy_termina'] is False and nuevo['con_aumento_termina'] is True:
            sorteo['hoy_no_termina_con_aumento_si'] += 1   # P2: sale wi_no_plan; se cuenta
        cat = categoria(nuevo)
        if cat == 'wi_short':
            sorteo[cat] += 1
            continue
        if cat not in cupo:                         # con un mutante puede salir otra cosa (p. ej. el aviso del porcentaje)
            sorteo['otro'] += 1
            continue
        if nuevo['plan'] == nuevo['amt'] / 2:
            sorteo['plan_igual_a_la_mitad'] += 1
            continue
        if tengo.get(cat, 0) >= cupo.get(cat, 0):
            sorteo['cupo_lleno'] += 1
            continue
        tengo[cat] += 1
        casos.append({'nombre': 'control_%02d' % (len(casos) + 1), 'estado': e, 'pct': pct})
    return casos, sorteo


# ---------------------------------------------------------------------------
# casos.json
# ---------------------------------------------------------------------------

def _entrada(estado, pct):
    e = copy.deepcopy(estado)
    return {'hoy': HOY, 'cur': e['cur'], 'salary': e['salary'], 'pct': pct, 'budget': e['budget'],
            'method': e['method'], 'debts': e['debts']}


def _caso(nombre, estado, pct, origen, con_vieja=True, nota=None):
    c = {'nombre': nombre, 'origen': origen, 'entrada': _entrada(estado, pct),
         'esperado': {lang: me_entra_mas(estado, pct, lang) for lang in ('es', 'en')}}
    if con_vieja:
        c['regla_vieja'] = {lang: me_entra_mas(estado, pct, lang, 'mitad') for lang in ('es', 'en')}
        es, vi = c['esperado']['es'], c['regla_vieja']['es']
        c['meses'] = {'plan_hoy': es['meses_plan_hoy'], 'con_plan': es['meses_con_aumento'],
                      'con_mitad': vi['meses_con_aumento'], 'n_con_plan': es['n'], 'n_con_mitad': vi['n']}
        c['iguales_en_pantalla'] = all(pantalla(c['esperado'][l]) == pantalla(c['regla_vieja'][l]) for l in ('es', 'en'))
    if nota:
        c['nota'] = nota
    return c


def armar_casos():
    out = {
        'que_es': 'Casos de ¿Y si…? › «Me entra más» con la regla de 6bu.22 (spec, commit 806fc426). Los genera ref_h9.py --casos.',
        'semilla_controles': SEMILLA,
        'como_leer': {
            'entrada': 'lo que usa «Me entra más»: hoy (no lo usa la cuenta), cur, salary, pct tal como se escribe en el campo, budget (S.budget), method y debts (S.debts).',
            'esperado': 'la salida de me_entra_mas con la regla nueva (simulate con S.budget + plan), en «es» y en «en».',
            'regla_vieja': 'la misma cuenta con simulate(S.debts, S.budget + amt/2, S.method), como antes del cambio.',
            'amt': 'S.salary * pct / 100, sin redondear.',
            'M': 'Math.round(amt): el número de «Más al mes».',
            'plan': 'floor(M/2): «Va al plan». Es lo que se suma al pago en la simulación.',
            'tuyo': 'M - plan: «Para vos».',
            'meses_plan_hoy': 'meses de simulate(S.debts, S.budget, S.method); null si no termina.',
            'meses_con_aumento': 'meses de simulate(S.debts, S.budget + plan, S.method); null si no termina.',
            'diferencia_meses': 'meses_plan_hoy - meses_con_aumento, sin tope.',
            'n': 'max(0, diferencia_meses): los meses de «Terminás antes».',
            'tarde': 'max(0, -diferencia_meses): los meses de «Terminás después» (P1, l. 7669).',
            'terminas_antes / terminas_despues': 'la cajita de los meses: clave del texto (month_one o wi_months), n y texto; sale una sola de las dos, o ninguna si los meses son iguales (entonces sale wi_same).',
            'resultado': 'cajitas | wi_short | wi_raise_hint | wi_no_plan (este también cuando el plan de hoy no termina, P2).',
            'cajitas': 'en su orden (T5): clave, rótulo, valor y texto del número. En inglés el texto de los meses es null: es el del diccionario, sin cambio (P4); se comparan clave_del_texto y valor.',
            'v8': 'la respuesta de la v8 (PASE fila 33): la cajita grande, las filas y lo que va debajo.',
            'texto null': 'el spec no escribe ese texto: es el del diccionario, sin cambio (P4, l. 7672); se compara la clave y el número.',
        },
        'dolares': [],
        'spec_ejemplos': [],
        'controles_colones': [],
    }
    for c in CASOS_DOLARES:
        out['dolares'].append(_caso(c['nombre'], _sin_pct(c), c['pct'], 'casos_entrada.json (anexo H9)'))
    se = out['spec_ejemplos']
    se.append(_caso('tarjeta_2pct', TARJETA, '2', 'la tarjeta de l. 7666 con «2»: «Terminás antes» con 1 mes (T5, l. 2678)'))
    for i, (txt, _m, _p, _t) in enumerate(TABLA):
        se.append(_caso('tabla_%02d' % (i + 1), ESTADO_TABLA, txt, '6bu.22, tabla de l. 7678 y prueba de l. 7689 a 7692', con_vieja=False))
    for cur, M, _p, _t in REPARTO:
        est = {'cur': cur, 'salary': M, 'budget': 300000 if cur == '₡' else 600, 'method': 'snowball',
               'debts': [{'id': 'a', 'name': 'Tarjeta', 'type': 'card', 'balance': 3000000 if cur == '₡' else 6000,
                          'apr': 24, 'min': 120000 if cur == '₡' else 240, 'due': 5, 'ins': 0}]}
        se.append(_caso('reparto_%s%d' % ('crc' if cur == '₡' else 'usd', M), est, '100',
                        'reparto de l. 7674: con «100», «Más al mes» = el salario', con_vieja=False))
    for txt in ('5', '150', ''):
        se.append(_caso('corto_%s' % (txt or 'vacio'), ESTADO_CORTO, txt, 'pago bajo los mínimos: wi_short primero (l. 7621, 7637, 7649)', con_vieja=False))
    se.append(_caso('sin_plan', ESTADO_SIN_PLAN, '1', 'wi_no_plan sale de simulate(S.debts, S.budget + plan, S.method) (l. 7666), sola (l. 7619)'))
    se.append(_caso('hoy_no_termina', ESTADO_SIN_PLAN, '5', 'P2 (l. 7670): el plan de hoy no termina y con el aumento sí: wi_no_plan, como hoy'))
    se.append(_caso('mas_tarde_colones', ESTADO_MAS_TARDE_CRC, '2',
                    'P1 (l. 7669; Wil, 21 nov 18:30:48Z): con el aumento termina más tarde, 21 → 22 meses: «Terminás después 1 mes»'))
    se.append(_caso('mas_tarde_dolares', ESTADO_MAS_TARDE_USD, '2',
                    'P1 (l. 7669; Wil, 21 nov 18:30:48Z): con el aumento termina más tarde, 40 → 42 meses: «Terminás después 2 meses»'))
    casos, sorteo = controles()
    for c in casos:
        out['controles_colones'].append(_caso(c['nombre'], c['estado'], c['pct'], 'al azar, semilla %d' % SEMILLA))
    out['sorteo_controles'] = sorteo
    return out


# ---------------------------------------------------------------------------
# Autoprueba
# ---------------------------------------------------------------------------

class Cuenta:
    def __init__(self):
        self.ok, self.total, self.fallas = 0, 0, []

    def ver(self, nombre, cond, detalle=''):
        self.total += 1
        if cond:
            self.ok += 1
        else:
            self.fallas.append(nombre)
            print('FALLA  %s  %s' % (nombre, detalle))


def _copia_intacta():
    with open(os.path.abspath(__file__), encoding='utf-8') as f:
        src = f.read()
    a = src.index('(tal cual, sin tocar) ---\n') + len('(tal cual, sin tocar) ---\n')
    b = src.index('# --- FIN DE LA COPIA ---')
    return hashlib.md5(src[a:b].encode('utf-8')).hexdigest() == MD5_COPIA


def autoprueba():
    k = Cuenta()
    T = TEXTOS

    # 0. La copia del motor no cambió
    k.ver('copia_mathcheck_7_73_intacta', _copia_intacta())

    # A. El ejemplo de la tarjeta (l. 7666): $17, $8, $9 y wi_same, sin «Terminás antes»
    for lang in ('es', 'en'):
        r = me_entra_mas(TARJETA, '1', lang)
        k.ver('A_tarjeta_M_plan_tuyo_%s' % lang, (r['M'], r['plan'], r['tuyo']) == (17, 8, 9), (r['M'], r['plan'], r['tuyo']))
        k.ver('A_tarjeta_textos_%s' % lang,
              [(c['rotulo'], c['texto']) for c in r['cajitas']] ==
              [(T['wi_more'][lang], '$17'), (T['wi_plan'][lang], '$8'), (T['wi_yours'][lang], '$9')],
              [(c['rotulo'], c['texto']) for c in r['cajitas']])
        k.ver('A_tarjeta_sin_terminas_antes_%s' % lang, not r['sale_terminas_antes'] and r['n'] == 0, (r['sale_terminas_antes'], r['n']))
        k.ver('A_tarjeta_wi_same_%s' % lang, r['sale_wi_same'] and r['wi_same']['texto'] == T['wi_same'][lang])
        k.ver('A_tarjeta_simula_158_%s' % lang, r['pago_simulado'] == 158 and r['meses_con_aumento'] == r['meses_plan_hoy'])
        k.ver('A_tarjeta_sin_wi_no_plan_%s' % lang, not r['sale_wi_no_plan'])
        k.ver('A_tarjeta_v8_%s' % lang, r['v8'] == {'grande': 'wi_more', 'filas': ['wi_plan', 'wi_yours'], 'abajo': ['wi_same']}, r['v8'])
    v = me_entra_mas(TARJETA, '1', 'es', 'mitad')   # «Antes decía «Terminás antes 1 mes» (simulaba $8.50)»
    k.ver('A_tarjeta_regla_vieja_1_mes', v['pago_simulado'] == 158.5 and v['sale_terminas_antes'] and v['terminas_antes']['texto'] == '1 mes',
          (v['pago_simulado'], v['terminas_antes']))
    # cuenta aparte de una deuda sola (C1 a C3) para los meses de la tarjeta
    k.ver('A_tarjeta_meses_cuenta_aparte', (meses_una_deuda(2031, 24, 150), meses_una_deuda(2031, 24, 158), meses_una_deuda(2031, 24, 158.5)) ==
          (me_entra_mas(TARJETA, '1', 'es')['meses_plan_hoy'], me_entra_mas(TARJETA, '1', 'es')['meses_con_aumento'], v['meses_con_aumento']))

    # A2. «1 mes» y no «1 meses» con la regla nueva (T5, l. 2678): la tarjeta con «2»
    r = me_entra_mas(TARJETA, '2', 'es')
    k.ver('A2_un_mes_es', r['n'] == 1 and r['terminas_antes'] == {'clave': 'month_one', 'n': 1, 'texto': '1 mes'}, r['terminas_antes'])
    k.ver('A2_un_mes_v8', r['v8'] == {'grande': 'wi_sooner', 'filas': ['wi_more', 'wi_plan', 'wi_yours'], 'abajo': []}, r['v8'])
    k.ver('A2_sin_wi_same_con_n', not r['sale_wi_same'])
    k.ver('A2_cuatro_cajitas_en_orden', [c['clave'] for c in r['cajitas']] == ['wi_more', 'wi_plan', 'wi_yours', 'wi_sooner'])
    re_ = me_entra_mas(TARJETA, '2', 'en')
    k.ver('A2_un_mes_en_clave', re_['terminas_antes'] == {'clave': 'month_one', 'n': 1, 'texto': None}, re_['terminas_antes'])
    k.ver('A2_meses_cuenta_aparte', meses_una_deuda(2031, 24, 150 + r['plan']) == r['meses_con_aumento'])

    # B. Reparto (l. 7664 y 7674)
    for cur, M, p, t in REPARTO:
        k.ver('B_repartir_%s%d' % (cur, M), repartir(M) == (p, t), repartir(M))
        est = {'cur': cur, 'salary': M, 'budget': 300000 if cur == '₡' else 600, 'method': 'snowball',
               'debts': [{'id': 'a', 'name': 'T', 'type': 'card', 'balance': 3000000 if cur == '₡' else 6000,
                          'apr': 24, 'min': 120000 if cur == '₡' else 240, 'due': 5, 'ins': 0}]}
        for lang in ('es', 'en'):
            r = me_entra_mas(est, '100', lang)
            k.ver('B_reparto_pantalla_%s%d_%s' % (cur, M, lang),
                  [c['texto'] for c in r['cajitas'][:3]] == [money(M, cur), money(p, cur), money(t, cur)] and r['plan'] + r['tuyo'] == r['M'],
                  [c['texto'] for c in r['cajitas'][:3]])
    k.ver('B_money_formato', (money(175812.5, '₡'), money(1450000, '₡'), money(8, '$')) == ('₡175,813', '₡1,450,000', '$8'))

    # C. La tabla de 6bu.22 (l. 7678 a 7684) y sus pruebas (l. 7689 a 7692)
    for txt, M, p, t in TABLA:
        for lang in ('es', 'en'):
            r = me_entra_mas(ESTADO_TABLA, txt, lang)
            nom = 'C_tabla_%r_%s' % (txt, lang)
            if M is None:
                k.ver(nom, r['resultado'] == 'wi_raise_hint' and r['cajitas'] == [] and r['mensaje']['texto'] == T['wi_raise_hint'][lang],
                      (r['resultado'], r['M']))
            else:
                k.ver(nom, (r['M'], r['plan'], r['tuyo']) == (M, p, t) and r['resultado'] == 'cajitas'
                      and r['cajitas'][0]['texto'] == money(M, '₡'), (r['M'], r['plan'], r['tuyo'], r['resultado']))
    r = me_entra_mas(ESTADO_TABLA, '12,125', 'es')
    k.ver('C_12125_es_money_de_la_cuenta', r['amt'] == 1450000 * 12.125 / 100 and r['cajitas'][0]['texto'] == money(1450000 * 12.125 / 100, '₡') == '₡175,813')
    k.ver('C_numero_en_vez_de_texto', leer_pct(12.125) == 12.125 and leer_pct(100) == 100.0 and leer_pct(0.5) is None and leer_pct(True) is None)

    # D. plan = 0 (l. 7666): los meses del plan de hoy y wiSame(), que es wi_same (P3, l. 7671)
    est = _sin_pct(CASOS_DOLARES[3])
    for lang in ('es', 'en'):
        r = me_entra_mas(est, '1', lang)
        k.ver('D_plan_cero_reparto_%s' % lang, (r['M'], r['plan'], r['tuyo']) == (1, 0, 1) and r['cajitas'][0]['texto'] == '$1', (r['M'], r['plan'], r['tuyo']))
        k.ver('D_plan_cero_meses_de_hoy_%s' % lang, r['meses_con_aumento'] == r['meses_plan_hoy'] and r['n'] == 0)
        k.ver('D_plan_cero_wi_same_%s' % lang, r['sale_wi_same'] and not r['sale_terminas_antes'])
    v = me_entra_mas(est, '1', 'es', 'mitad')
    k.ver('D_plan_cero_distingue_la_regla_vieja', v['n'] is not None and v['n'] > 0, v['n'])
    k.ver('D_plan_cero_meses_cuenta_aparte', meses_una_deuda(1000, 0, 10) == me_entra_mas(est, '1', 'es')['meses_plan_hoy'])

    # E. Los otros dos de dólares (anexo H9 y l. 7666: con la regla nueva «Terminás antes» sube 1 en 22 y baja 2 en 3)
    for c, delta in ((CASOS_DOLARES[1], +1), (CASOS_DOLARES[2], -2)):
        e = _sin_pct(c)
        nv, vj = me_entra_mas(e, c['pct'], 'es'), me_entra_mas(e, c['pct'], 'es', 'mitad')
        k.ver('E_%s_diferencia_%+d' % (c['nombre'], delta), nv['n'] is not None and vj['n'] is not None and nv['n'] - vj['n'] == delta,
              (nv['n'], vj['n']))
        k.ver('E_%s_terminas_antes_sin_wi_same' % c['nombre'], nv['sale_terminas_antes'] and not nv['sale_wi_same'])
        d = e['debts'][0]
        k.ver('E_%s_meses_cuenta_aparte' % c['nombre'],
              (meses_una_deuda(d['balance'], d['apr'], e['budget']), meses_una_deuda(d['balance'], d['apr'], e['budget'] + nv['plan']),
               meses_una_deuda(d['balance'], d['apr'], e['budget'] + vj['sumado_al_pago'])) ==
              (nv['meses_plan_hoy'], nv['meses_con_aumento'], vj['meses_con_aumento']))
        ne = me_entra_mas(e, c['pct'], 'en')
        k.ver('E_%s_mismos_numeros_en_ingles' % c['nombre'], (ne['n'], ne['M'], ne['plan'], ne['tuyo']) == (nv['n'], nv['M'], nv['plan'], nv['tuyo']))

    # F. Controles en colones (l. 7666: «0 de 1,903»): con plan y con amt/2 se ve lo mismo
    casos, sorteo = controles()
    k.ver('F_veinte_controles', len(casos) == 20, len(casos))
    for c in casos:
        for lang in ('es', 'en'):
            nv, vj = me_entra_mas(c['estado'], c['pct'], lang), me_entra_mas(c['estado'], c['pct'], lang, 'mitad')
            k.ver('F_%s_%s_igual' % (c['nombre'], lang), pantalla(nv) == pantalla(vj), (nv['n'], vj['n']))
            k.ver('F_%s_%s_menos_de_un_colon' % (c['nombre'], lang), nv['amt'] is not None and abs(nv['plan'] - nv['amt'] / 2) < 1)
    k.ver('F_sorteo_sin_distintos', sorteo['distintos'] == 0, sorteo['distintos'])

    # G. Reglas que valen en todo caso (l. 7664, 7666, T5)
    todos = [(e, p) for e, p in [(_sin_pct(c), c['pct']) for c in CASOS_DOLARES]] + [(c['estado'], c['pct']) for c in casos] + \
            [(TARJETA, '2'), (ESTADO_MAS_TARDE_CRC, '2'), (ESTADO_MAS_TARDE_USD, '2'), (ESTADO_SIN_PLAN, '1'), (ESTADO_SIN_PLAN, '5')]
    for i, (e, p) in enumerate(todos):
        antes = copy.deepcopy(e)
        for lang in ('es', 'en'):
            r = me_entra_mas(e, p, lang)
            g = 'G_%02d_%s' % (i, lang)
            k.ver(g + '_suma_M', r['plan'] + r['tuyo'] == r['M'] and r['plan'] == r['M'] // 2)
            k.ver(g + '_simula_con_plan', r['sumado_al_pago'] == r['plan'])
            if r['resultado'] == 'cajitas':
                P_, R_ = r['meses_plan_hoy'], r['meses_con_aumento']
                k.ver(g + '_n_y_tarde', r['n'] == max(0, P_ - R_) and r['tarde'] == max(0, R_ - P_), (r['n'], r['tarde']))
                k.ver(g + '_antes_si_R_menor', r['sale_terminas_antes'] == (R_ < P_))
                k.ver(g + '_despues_si_R_mayor', r['sale_terminas_despues'] == (R_ > P_))
                k.ver(g + '_wi_same_si_R_igual', r['sale_wi_same'] == (R_ == P_))
            k.ver(g + '_wi_no_plan_si_alguno_no_termina', r['sale_wi_no_plan'] == (r['con_aumento_termina'] is False or r['plan_hoy_termina'] is False))
        k.ver('G_%02d_no_toca_el_estado' % i, e == antes)

    # H. wi_short primero (l. 7621, 7637, 7649), con un porcentaje bueno, uno malo y vacío
    for txt in ('5', '150', ''):
        for lang in ('es', 'en'):
            r = me_entra_mas(ESTADO_CORTO, txt, lang)
            k.ver('H_corto_%r_%s' % (txt, lang), r['resultado'] == 'wi_short' and r['cajitas'] == [] and r['mensaje']['clave'] == 'wi_short', r['resultado'])

    # I. wi_no_plan sola, si alguno de los dos planes no termina (l. 7666, 7619; P2, l. 7670)
    for lang in ('es', 'en'):
        r = me_entra_mas(ESTADO_SIN_PLAN, '1', lang)
        k.ver('I_sin_plan_%s' % lang, r['resultado'] == 'wi_no_plan' and r['cajitas'] == [] and r['mensaje']['texto'] == T['wi_no_plan'][lang]
              and r['con_aumento_termina'] is False, r['resultado'])
    for lang in ('es', 'en'):
        r = me_entra_mas(ESTADO_SIN_PLAN, '5', lang)
        k.ver('I_P2_hoy_no_termina_%s' % lang, r['resultado'] == 'wi_no_plan' and r['cajitas'] == [] and not r['sale_terminas_antes']
              and not r['sale_wi_same'] and r['mensaje']['texto'] == T['wi_no_plan'][lang]
              and r['plan_hoy_termina'] is False and r['con_aumento_termina'] is True, r['resultado'])

    # J. P1 (l. 7669; Wil, 21 nov 18:30:48Z): si R > P, «Terminás después» con wiMo(R − P), en el lugar de «Terminás antes»
    #    (en la v8, la grande); wiSame() solo si R = P. Los meses son los de l. 7669: ₡ 21 → 22 y $ 40 → 42.
    for nom, e, hoy_m, con_m, texto_es in (('crc', ESTADO_MAS_TARDE_CRC, 21, 22, '1 mes'), ('usd', ESTADO_MAS_TARDE_USD, 40, 42, '2 meses')):
        tarde = con_m - hoy_m
        for lang in ('es', 'en'):
            r = me_entra_mas(e, '2', lang)
            j = 'J_mas_tarde_%s_%s' % (nom, lang)
            k.ver(j + '_meses_de_l7669', (r['meses_plan_hoy'], r['meses_con_aumento']) == (hoy_m, con_m), (r['meses_plan_hoy'], r['meses_con_aumento']))
            k.ver(j + '_n_0_tarde', r['n'] == 0 and r['tarde'] == tarde, (r['n'], r['tarde']))
            k.ver(j + '_cajitas', [c['clave'] for c in r['cajitas']] == ['wi_more', 'wi_plan', 'wi_yours', 'wi_later']
                  and r['cajitas'][3]['rotulo'] == T['wi_later'][lang] and r['cajitas'][3]['valor'] == tarde,
                  [c['clave'] for c in r['cajitas']])
            k.ver(j + '_texto_meses', r['terminas_despues'] == {'clave': 'month_one' if tarde == 1 else 'wi_months', 'n': tarde,
                                                                 'texto': texto_es if lang == 'es' else None}, r['terminas_despues'])
            k.ver(j + '_sin_wi_same_ni_antes', r['sale_terminas_despues'] and not r['sale_wi_same'] and not r['sale_terminas_antes'])
            k.ver(j + '_v8_grande', r['v8'] == {'grande': 'wi_later', 'filas': ['wi_more', 'wi_plan', 'wi_yours'], 'abajo': []}, r['v8'])
    k.ver('J_texto_wi_later', (T['wi_later']['es'], T['wi_later']['en']) == ('Terminás después', 'You finish later'))

    # K. Paridad de los textos: cada clave tiene los dos idiomas o le faltan los dos al spec, salvo los meses en inglés
    for clave, d in T.items():
        k.ver('K_paridad_%s' % clave, set(d) == {'es', 'en'} and ((d['es'] is None) == (d['en'] is None) or clave in ('month_one', 'wi_months')))

    # L. casos.json al día (no con mutantes: ahí se mide solo lo de arriba)
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'casos.json')
    if MUTANTE:
        print('(con mutante %s no se compara casos.json)' % MUTANTE)
    elif os.path.exists(ruta):
        with open(ruta, encoding='utf-8') as f:
            guardado = json.load(f)
        k.ver('L_casos_json_al_dia', guardado == json.loads(json.dumps(armar_casos(), ensure_ascii=False)))
    else:
        print('(casos.json no está: corré --casos para escribirlo)')

    print('%d de %d' % (k.ok, k.total))
    return k


def correr_mutantes():
    base = subprocess.run([sys.executable, '-I', os.path.abspath(__file__)], capture_output=True, text=True,
                          env={k: v for k, v in os.environ.items() if k != 'REF_H9_MUTANTE'})
    ultima = (base.stdout.strip().splitlines() or [''])[-1]
    print('sin mutante: %s, código %d' % (ultima, base.returncode))
    todos = base.returncode == 0
    for n, desc in MUTANTES.items():
        env = dict(os.environ, REF_H9_MUTANTE=n)
        p = subprocess.run([sys.executable, '-I', os.path.abspath(__file__)], capture_output=True, text=True, env=env)
        lineas = p.stdout.strip().splitlines()
        fallas = [l.split()[1] for l in lineas if l.startswith('FALLA')]
        termino = bool(lineas) and re.fullmatch(r'\d+ de \d+', lineas[-1]) is not None and 'Traceback' not in p.stderr
        atrapado = p.returncode == 1 and termino      # una caída no cuenta como atrapado
        todos = todos and atrapado
        estado = 'ATRAPADO' if atrapado else ('SE CAE (no cuenta)' if not termino else 'NO ATRAPADO')
        print('mutante %-2s %-58s %s  (%s; p. ej. %s)' % (n, desc, estado, lineas[-1] if termino else 'sin «X de Y»',
                                                         ', '.join(fallas[:3])))
    print('todos atrapados' if todos else 'HAY MUTANTES SIN ATRAPAR')
    return 0 if todos else 1


def main(argv):
    if '--mutantes' in argv:
        return correr_mutantes()
    if '--casos' in argv:
        if MUTANTE:
            print('no escribo casos.json con un mutante puesto (REF_H9_MUTANTE=%s)' % MUTANTE)
            return 1
        out = armar_casos()
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'casos.json')
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print('casos.json: %d de dólares, %d del spec, %d controles' % (
            len(out['dolares']), len(out['spec_ejemplos']), len(out['controles_colones'])))
        return 0
    k = autoprueba()
    return 0 if k.ok == k.total else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
