# Compara la salida de reparto.py (la app) con modelo_6aa.py (el spec). Solo lee.
# Uso: python compara.py <nueva.json> [<nueva2.json> ...] [--base <base.json>]
import json, sys
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_FLOOR
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modelo_6aa import reparto as modelo  # noqa: E402

args = sys.argv[1:]
base = None
if '--base' in args:
    i = args.index('--base'); base = args[i + 1]; args = args[:i] + args[i + 2:]


def D(x):
    return Decimal(str(x))


def c2(x):
    return D(x).quantize(Decimal('0.01'))


def money(x, cur='₡'):  # como money() de la app: Math.round y comas
    r = int((D(x) + Decimal('0.5')).to_integral_value(rounding=ROUND_FLOOR))
    return cur + format(r, ',')


fallas = defaultdict(list)
cuenta = Counter()
obs = defaultdict(list)
casos = []
for f in args:
    R = json.load(open(f, encoding='utf-8'))
    assert R.get('tiene_6aa'), f
    if R.get('errores_consola'):
        fallas['errores_consola'].append((f, R['errores_consola'][:3]))
    for c in R['casos']:
        c['_f'] = f; casos.append(c)


def falla(k, c, msg=''):
    fallas[k].append((c['_f'].split('/')[-1], c['estado'], c['elegida'], c['monto'], c['campo'], msg))


for c in casos:
    a, m = c['app'], c['modelo']
    cuenta['casos'] += 1
    if 'error' in a:
        falla('error_js', c, a['error']); continue
    tipo = m['tipo']; cuenta[tipo] += 1
    S0 = {k: c2(v) for k, v in c['info']['saldos'].items()}
    P = a['pagos']
    if D(a['leido']) != D(c['monto']):
        falla('monto_leido', c, a['leido'])
    xc0 = a['xc'][0]
    if not a['okShared']:
        falla('respaldo', c)
    if tipo == 'una':
        el = c['elegida']; k = min(c2(c['monto']), S0[el])
        if len(P) != 1 or P[0]['debt'] != el or c2(P[0]['total']) != k or P[0]['grp'] is not None:
            falla('una_partes', c, P)
        if a['campo_visible']:
            falla('una_campo_visible', c)
        if a['boton'] != a['cand']['b1']:
            falla('una_boton', c, a['boton'])
        if a['xc'][1] != xc0 + 1:
            falla('una_xc', c, a['xc'])
    elif tipo == 'no':
        cuenta['no_' + m['aviso']] += 1
        if P:
            falla('no_anoto', c, P)
        esp = a['cand']['all'] if m['aviso'] == 'extra_over_all' else a['cand']['one']
        if a['aviso'] != esp:
            falla('no_aviso', c, (a['aviso'], esp))
        if m['aviso'] == 'extra_over_all' and money(m['total']) not in a['aviso']:
            falla('no_total', c, (a['aviso'], money(m['total'])))
        if not a['aviso_rojo'] or a['campo_visible']:
            falla('no_rojo_o_campo', c, (a['aviso_rojo'], a['campo_visible']))
        if {k: c2(v) for k, v in a['saldos_despues'].items()} != S0:
            falla('no_saldos', c)
        if a['xc'][1] != xc0:
            falla('no_xc', c, a['xc'])
    else:
        # El campo: la app debe traer la sugerida (o la que pidió la prueba). Si trae otra, se anota aparte y el resto se compara
        # contra el modelo con el campo que la app tenía (así un solo error no tapa los demás).
        if a['campo_valor'] != (c['campo'] or m['sugerida']):
            falla('campo_valor', c, a['campo_valor'])
            m = modelo(c['info']['saldos'], c['info']['vivas'], c['info']['orden'], c['elegida'], D(c['monto']), a['campo_valor'])
            m = json.loads(json.dumps(m, default=str)); cuenta['recalculado_con_campo_de_la_app'] += 1
        esp = [(i, c2(x)) for i, x in m['partes']]
        got = [(p['debt'], c2(p['total'])) for p in P]
        if got != esp:
            falla('partes', c, (got, esp))
        n = len(esp); cuenta['reparte_n%d' % n] += 1
        g = {p['grp'] for p in P}
        if n > 1 and (len(g) != 1 or None in g or len(next(iter(g))) > 40):
            falla('grp', c, g)
        if any(not p['extra'] or p['interest'] != 0 or p['ins'] != 0 for p in P):
            falla('extra_int_ins', c)
        if len({p['date'] for p in P}) != 1:
            falla('fecha', c)
        ce = {p['debt']: c2(p['cero']) for p in P if p['cero'] is not None}
        if ce != {k: c2(v) for k, v in m['ceros'].items()}:
            falla('cero', c, (ce, m['ceros']))
        if {k: c2(v) for k, v in a['saldos_despues'].items()} != {k: c2(v) for k, v in m['nuevos'].items()}:
            falla('saldos', c, (a['saldos_despues'], m['nuevos']))
        if any(p['gave'] is not None for p in P[:-1]):
            falla('gave_no_ultima', c)
        if a['opciones'] != m['opciones']:
            falla('opciones', c, (a['opciones'], m['opciones']))
        if not a['campo_visible'] or a['aviso_rojo']:
            falla('campo_o_rojo', c, (a['campo_visible'], a['aviso_rojo']))
        if a['boton'] != a['cand']['bp']:
            falla('boton', c, a['boton'])
        if a['aviso'] != a['cand']['pass']:
            falla('aviso', c, (a['aviso'], a['cand']['pass']))
        if a['bajo'] != money(m['suma']):
            falla('cajita_bajo', c, (a['bajo'], money(m['suma'])))
        tp = [x for x in a['toasts'] if x.startswith('Pago anotado')]
        if n > 1 and not (len(tp) == 1 and tp[0].startswith('Pago anotado en %d deudas.' % n)):
            falla('toast', c, a['toasts'])
        if a['xc'][1] != xc0 + 1:
            falla('xc', c, a['xc'])
        # Lo que dice el aviso contra lo que se anota (observaciones, no fallas del modelo)
        nombres = c['info']['nombres']
        resto = c2(D(c['monto']) - S0[c['elegida']])
        if n >= 3:
            obs['T1_aviso_un_destino_pero_reparte_en_mas'].append((c['estado'], c['elegida'], c['monto'], a['aviso'], [(nombres[i], str(x)) for i, x in esp]))
        if c['campo'] and c['campo'] != m['sugerida']:
            obs['T2_aviso_nombra_la_sugerida_con_otra_en_el_campo'].append((c['estado'], a['aviso'], nombres[c['campo']]))
        if any(x < 1 for _, x in esp[1:]):
            obs['T3_parte_menor_de_1'].append((c['estado'], c['monto'], [(nombres[i], str(x)) for i, x in esp]))
        if D(m['sobra']) > 0:
            obs['T4_sobra_sin_anotar'].append((c['estado'], c['monto'], str(m['sobra']), str(sum(c2(p['total']) for p in P))))
    # Deshacer: todo vuelve
    if P:
        dz = a.get('deshacer') or {}
        cuenta['deshacer'] += 1
        if not (dz.get('saldos_iguales') and dz.get('pagos_iguales') and dz.get('earned_igual') and dz.get('xc') == xc0):
            falla('deshacer', c, dz)
        tot = sum(c2(p['total']) for p in P)
        if money(tot) not in (a.get('pregunta') or ''):
            falla('deshacer_pregunta', c, (a.get('pregunta'), money(tot)))

# La base (v7.83.1) con los mismos estados: lo que no se pasa queda igual
if base:
    B = json.load(open(base, encoding='utf-8'))
    idx = {(c['estado'], c['elegida'], c['monto'], c['campo']): c for c in B['casos']}
    for c in casos:
        if c['modelo']['tipo'] != 'una' or 's11' not in c['_f']:
            continue
        b = idx.get((c['estado'], c['elegida'], c['monto'], c['campo']))
        if not b:
            continue
        if b['g'] != c['g']:
            falla('base_estado_distinto', c); continue
        cuenta['base_comparados'] += 1
        ka = [(p['debt'], p['total'], p['cero']) for p in c['app']['pagos']]
        kb = [(p['debt'], p['total'], p['cero']) for p in b['app']['pagos']]
        if ka != kb or c['app']['saldos_despues'] != b['app']['saldos_despues'] or [x for x in c['app']['toasts'] if x.startswith('Pago')] != [x for x in b['app']['toasts'] if x.startswith('Pago')] or c['app']['aviso'] != b['app']['aviso'] or c['app']['bajo'] != b['app']['bajo']:
            falla('base_distinta', c, (ka, kb, c['app']['toasts'], b['app']['toasts'], c['app']['aviso'], b['app']['aviso']))
    # Cómo se ve en la base un monto que se pasa (para el informe)
    vb = Counter()
    for b in B['casos']:
        if b['modelo']['tipo'] == 'reparte':
            vb['base_reparte_anotados_%d' % len(b['app']['pagos'])] += 1
            if len(obs['base_ejemplo']) < 2:
                obs['base_ejemplo'].append((b['monto'], b['app']['aviso'], b['app']['boton']))
    cuenta.update(vb)

print(json.dumps({'cuenta': cuenta, 'fallas': {k: (len(v), v[:4]) for k, v in fallas.items()},
                  'obs': {k: (len(v), v[:3]) for k, v in obs.items()}}, ensure_ascii=False, indent=1, default=str))
