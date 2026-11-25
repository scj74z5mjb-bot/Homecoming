# calcula.py · lo que espera la referencia de Revisión (p210_ref.py v5, copiada tal cual de /mnt/project-files/revision/2026-11-24-p210-ref/) para
# cada caso de pago-del-mes.cjs. Lee una lista JSON por stdin y escribe otra por stdout. No lee la app: los datos (deudas, pagos, el orden de
# wiOrder(), la deuda del campo, la parte del plan) se los pasa la prueba, como pide la referencia («Lo que NO modela … se le pasa como dato»).
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p210_ref as R

def uno(c):
    D = {d['id']: d for d in c['deudas']}
    del_mes = c['modo'] == 'mes'
    r = R.repartir(D, c['pagos'], c['elegida'], c.get('campo'), c['orden'], c['monto'], c.get('fecha') or '', c['hoy'], c['mon'], del_mes=del_mes)
    f = R.okdate(c.get('fecha') or '', c['hoy'])
    # lo que necesita cada una (para el texto del aviso) y lo que falta de interés y póliza (para la forma del texto, 4 d)
    nec = {i: R.necesita(D[i], c['pagos'], f, c['hoy'], c['mon']) for i in D}
    pend = {i: R.pendientes(D[i], c['pagos'], f, c['hoy'], c['mon'])[1:] for i in D}
    out = {'n': c['n'], 'guarda': r['guarda'], 'se_pasa': r.get('se_pasa'), 'fecha': f, 'nec': nec, 'pend': pend, 'tope': r.get('tope')}
    if r['guarda']:
        P = r['partes']; out['partes'] = P; out['sobra'] = r['sobra']
        out['baja'] = R.cents(sum(p['baja'] for p in P))
        # la pregunta (punto 3, 6t.4): solo con un pago «del mes»; la parte del plan es dato
        p0 = P[0]; d0 = D[p0['deuda']]
        pago = {'debt': p0['deuda'], 'date': f, 'total': p0['total'], 'interest': p0['interest'], 'ins': p0['ins']}
        if not del_mes: pago['extra'] = True
        out['pregunta'] = bool(R.sale_pregunta(d0, c['pagos'], pago, p0['saldo'], c.get('parte_plan') or 0, c['hoy'], c['mon'], reparte=len(P) > 1))
        out['deshacer'] = {p['deuda']: R.deshacer(p['saldo'], p) for p in P}
    return out

print(json.dumps([uno(c) for c in json.load(sys.stdin)]))
