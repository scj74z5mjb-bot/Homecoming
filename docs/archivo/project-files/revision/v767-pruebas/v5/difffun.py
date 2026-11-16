import sys, difflib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from funciones_lib import cuerpo
a, b = sys.argv[1], sys.argv[2]
ta, tb = open(a, encoding='utf-8').read(), open(b, encoding='utf-8').read()
for n in sys.argv[3:]:
    x, _ = cuerpo(ta, n); y, _ = cuerpo(tb, n)
    xs = (x or '').replace(';', ';\n').replace('*/', '*/\n').splitlines()
    ys = (y or '').replace(';', ';\n').replace('*/', '*/\n').splitlines()
    print('=====', n)
    for l in difflib.unified_diff(xs, ys, 'antes', 'despues', n=0, lineterm=''):
        print(l[:400])
