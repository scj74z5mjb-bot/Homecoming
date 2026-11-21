"""PM · revisión independiente de fix2_m6bh3: 6bh.3, 6t.7 punto 6 y 6y.2. Python puro."""
import importlib.util, json, os
from decimal import Decimal as D

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MODELOS = [os.path.join(ROOT, 'pruebas', 'rev761', p, 'modelo.py') for p in ('ronda2', 'ronda3', 'ronda4', 'ronda5')]
MODELOS.insert(0, os.path.join(ROOT, 'pruebas', 'rev761', 'modelo.py'))


def deuda(i, nombre, tipo, saldo, apr, mn):
    return dict(id=i, name=nombre, type=tipo, balance=saldo, apr=apr, min=mn, ins=0, due=15, onb=False)


def pago(i, deuda_id, total, interes):
    return dict(id=i, debt=deuda_id, date='2026-10-05', total=total, interest=interes, ins=0, extra=False)


def casos():
    medio = ([deuda('d0', 'Tarjeta Roja', 'card', 100000, 36, 5000), deuda('d1', 'Banco Azul', 'card', 297999.50, 24, 12000.90)],
             [pago('p1', 'd1', 8000.50, 6000)], 37001, 'snowball')
    n2 = ([deuda('d0', 'Tarjeta Roja', 'card', 50000, 12, 5000), deuda('d1', 'Banco Azul', 'card', 100000, 36, 2000.90)],
          [pago('p1', 'd1', 2000.50, 2000.50)], 17001, 'snowball')
    p0 = pago('p1', 'd1', 12000.50, 0)
    p0['cero'] = 0.30
    cero = ([deuda('d0', 'Tarjeta Roja', 'card', 50000, 36, 5000), deuda('d1', 'Banco Azul', 'card', 0, 24, 12000.90)],
            [p0], 27001, 'avalanche')
    return {'medio': (medio, ['78000.00', '293998.50'], 13),
            'n2': (n2, ['35500.00', '100998.50'], 11),
            'cero_sin_interes': (cero, ['36500.00', '0.00'], 3)}


def cargar(ruta, n):
    spec = importlib.util.spec_from_file_location('pm_modelo_' + str(n), ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    fallas = []
    total = 0
    for j, ruta in enumerate(MODELOS):
        m = cargar(ruta, j)
        for nombre, (entrada, fin_esperado, meses) in casos().items():
            ds, ps, pago_mes, metodo = entrada
            fin = m.fin_mes1_b([dict(d) for d in ds], ps, '2026-10', pago_mes, metodo)
            fin_leido = [str(x.quantize(D('0.01'))) for x in fin]
            termina = m.terminas_b(ds, ps, '2026-10', pago_mes, metodo)
            ok = fin_leido == fin_esperado and termina == meses
            total += 1
            print(json.dumps({'modelo': os.path.relpath(ruta, ROOT), 'caso': nombre, 'ok': ok,
                              'fin': fin_leido, 'terminas': termina}, ensure_ascii=False))
            if not ok:
                fallas.append(os.path.relpath(ruta, ROOT) + ':' + nombre)
    print(json.dumps({'casos': total, 'pasan': total - len(fallas), 'fallan': fallas}, ensure_ascii=False))
    assert not fallas, 'PM no cumple: ' + ', '.join(fallas)


if __name__ == '__main__':
    main()
