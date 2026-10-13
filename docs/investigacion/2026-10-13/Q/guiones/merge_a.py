# Lleva la hoja A (cambio de la O cerrada cbee521a a ffa287ee) a PF (8fb70f06) con merge-file de tres vías.
# Dos choques, los dos en el diccionario (ES y EN): PF agrega sus claves pp_/pf_ y la hoja A agrega ing_* en la misma línea.
# Se resuelven conservando las dos cosas: la línea de PF más las claves ing_* de la hoja A, justo después de px_esc_l.
# Uso: python3 merge_a.py <SP/q>  ->  escribe <SP/q>/Q-paso1.html (sin WEBP)
import os, sys, subprocess, hashlib
Q = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def md(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]
for p, w in (('t-PF/index.html', '8fb70f06'), ('t-O-cerrada/index.html', 'cbee521a'), ('t-O-hojaA/index.html', 'ffa287ee')):
    assert md(f'{Q}/{p}') == w, (p, md(f'{Q}/{p}'))
r = subprocess.run(['git', 'merge-file', '-p', f'{Q}/t-PF/index.html', f'{Q}/t-O-cerrada/index.html', f'{Q}/t-O-hojaA/index.html'], capture_output=True)
assert r.returncode == 2, r.returncode          # exactamente 2 choques
L = r.stdout.decode('utf-8').split('\n')
out, i, n = [], 0, 0
while i < len(L):
    if L[i].startswith('<<<<<<<'):
        assert L[i + 2] == '=======' and L[i + 4].startswith('>>>>>>>')
        ours, theirs = L[i + 1], L[i + 3]
        a = 'px_esc_l:"Salario escolar'
        # el tramo ing_* de la hoja A: desde 'ing_quin:' hasta antes de 'px_jar_left:'
        assert theirs.count('ing_quin:') == 1 and theirs.count('px_jar_left:') == 1 and ours.count('px_jar_left:') == 1 and 'ing_quin:' not in ours
        ing = theirs[theirs.index('ing_quin:'):theirs.index('px_jar_left:')]
        k = ours.index('px_jar_left:')
        out.append(ours[:k] + ing + ours[k:]); n += 1; i += 5
    else:
        out.append(L[i]); i += 1
assert n == 2
open(f'{Q}/Q-paso1.html', 'w', encoding='utf-8').write('\n'.join(out))
assert not any(l.startswith(('<<<<<<<', '>>>>>>>')) for l in out)
print('choques resueltos:', n, '| md5', md(f'{Q}/Q-paso1.html'))
