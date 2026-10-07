# Paridad del diccionario: cada clave px_ está en español y en inglés (y ninguna vacía en uno solo). Sin lookbehind en el código de la app; aquí es Python.
import re, sys
SP = '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
f = sys.argv[1] if len(sys.argv) > 1 else SP + '/maq-L/app/index.html'
L = [l for l in open(f, encoding='utf-8').read().split('\n') if not l.startswith('const WEBP=')]
i0 = next(i for i, l in enumerate(L) if l.startswith('const I18N={'))
ies = next(i for i in range(i0, len(L)) if L[i] == 'es:{' or L[i].startswith('es:{'))
ien = next(i for i in range(ies, len(L)) if L[i].startswith('en:{'))
es = '\n'.join(L[ies:ien]); en = '\n'.join(L[ien:ien + 600])
pat = re.compile(r'\b(px_[a-z0-9_]+):"((?:[^"\\]|\\.)*)"')
E = dict(pat.findall(es)); N = dict(pat.findall(en))
solo_es = sorted(set(E) - set(N)); solo_en = sorted(set(N) - set(E))
vac = sorted(k for k in E if (E[k] == '') != (N.get(k, 'x') == ''))
# marcadores {x} iguales en los dos idiomas
def marc(s): return sorted(re.findall(r'\{(\w+)\}', s))
dist = sorted(k for k in E if k in N and marc(E[k]) != marc(N[k]))
print('claves px_ es:', len(E), 'en:', len(N), '| solo es:', solo_es, '| solo en:', solo_en, '| vacía en uno solo:', vac, '| marcadores distintos:', dist)
sys.exit(1 if (solo_es or solo_en or vac or dist or not E) else 0)
