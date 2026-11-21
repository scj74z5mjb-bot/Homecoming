"""Compara numero_ysi de pruebas/rev761/ronda2/ronda2test.py en la v8 (c0f501e9) y en la unión (cfb8a11e).
Uso: python3 -I numero_ysi.py <ronda2test.py de la v8> <ronda2test.py de la unión>
(sacar cada uno con: git show c0f501e9:pruebas/rev761/ronda2/ronda2test.py > v8.py, y lo mismo con cfb8a11e)"""
import re, sys
def get(path):
    src = open(path, encoding='utf-8').read()
    f = re.search(r'^def numero_ysi.*?(?=^def )', src, re.S | re.M).group(0)
    ns = {'re': re}; exec(f, ns); return ns['numero_ysi']
v8, un = get(sys.argv[1]), get(sys.argv[2])
casos = ['Va a Moto Verde. Terminás antes 2 meses Menos intereses ₡1,727',
         'Va a Moto Verde. Terminás después 2 meses Menos intereses ₡1,727',
         'Va a Moto Verde. Más intereses ₡50 El mes en que terminás todo no cambia.',
         'It goes to Moto Verde. You finish later 1 month Less interest ₡10']
for c in casos: print(f'v8={v8(c)}  unión={un(c)}  ← {c}')
