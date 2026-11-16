import sys, collections
from analiza_n3 import leer, cheques
X = leer(sys.argv[1]); k = sys.argv[2]
G = collections.Counter()
for x in X.values():
    C, S, V = cheques(x)
    if not C.get(k, True):
        G[(x['hoy'], x['c'], 'p0=' + ('0' if x['p0'] == 0 else 'cerrado' if S['cerr0'] else 'medias'), 'p1=' + ('0' if x['p1'] == 0 else 'cerrado' if S['cerr1'] else 'medias'), 'k' + str(x['k']), 'x' + str(x['x']))] += 1
for g, n in sorted(G.items()): print(n, g)
