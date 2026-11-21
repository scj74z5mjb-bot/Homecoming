"""E8 · capital() descuenta red (6bh.3 b): para el saldo cuenta solo lo que bajó la deuda."""
import importlib.util, json, os
from decimal import Decimal as D

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RUTAS = [os.path.join(ROOT, 'pruebas', 'rev761', p, 'modelo.py') for p in ('', 'ronda2', 'ronda3', 'ronda4', 'ronda5')]


def main():
    fallas = []
    for n, ruta in enumerate(RUTAS):
        spec = importlib.util.spec_from_file_location('capital_red_' + str(n), ruta)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        p = dict(total=5073, interest=0, ins=0, red=0.65)
        obtenido = m.capital(p)
        esperado = D('5072.35')
        print(json.dumps({'modelo': os.path.relpath(ruta, ROOT), 'capital_con_red': str(obtenido), 'esperado': str(esperado)}))
        if obtenido != esperado:
            fallas.append(ruta)
        control = m.capital(dict(total=5073, interest=0, ins=0))
        if control != D('5073'):
            fallas.append(ruta + ':control')
    print(json.dumps({'casos': len(RUTAS) * 2, 'pasan': len(RUTAS) * 2 - len(fallas), 'fallan': len(fallas)}))
    assert not fallas, 'capital() no descuenta red: ' + ', '.join(fallas)


if __name__ == '__main__':
    main()
