# Texto nuevo de la maqueta E3 (regla 7): una clave en I18N.es y en I18N.en, junto a way_pct; y el carrusel la usa.
import sys
P = '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E3/app/index.html'
L = open(P, encoding='utf-8').read().split('\n')
es0 = next(i for i, l in enumerate(L) if l.startswith('es:{'))
en0 = next(i for i, l in enumerate(L) if l.startswith('en:{'))
def add(lo, hi, new):
    idx = [i for i in range(lo, hi) if 'way_pct:"{pct}%"' in L[i]]
    if len(idx) != 1 or L[idx[0]].count('way_pct:"{pct}%"') != 1: sys.exit('PARAR: way_pct no es único en el bloque')
    i = idx[0]; L[i] = L[i].replace('way_pct:"{pct}%"', 'way_pct:"{pct}%",' + new)
add(es0, en0, 'e3_pct:"{pct}% pagado"')
add(en0, len(L), 'e3_pct:"{pct}% paid"')
s = '\n'.join(L)
old = "<span class=\"dcar-pct\">${t('way_pct',{pct:pc})}</span>"
if s.count(old) != 1: sys.exit('PARAR: dcar-pct')
s = s.replace(old, "<span class=\"dcar-pct\">${t('e3_pct',{pct:pc})}</span>")
open(P, 'w', encoding='utf-8').write(s); print('ok')
