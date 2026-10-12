# Rearma maq-P/app/index.html = maq-P/index.sinwebp.html + la línea const WEBP= justo después de la línea que empieza con «const ART={».
# Comprueba el md5 de la línea (843b34cf, la de v7.57, N y O). No imprime nunca el contenido de la línea WEBP.
import os, hashlib
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = f'{SP}/maq-P'
L = open(f'{P}/index.sinwebp.html', encoding='utf-8').read().split('\n')
w = open(f'{P}/webp.line.txt', encoding='utf-8').read()
assert not any(l.startswith('const WEBP=') for l in L), 'la copia sin WEBP trae una línea WEBP'
ia = [k for k, l in enumerate(L) if l.startswith('const ART={')]
assert len(ia) == 1, ia
assert w.startswith('const WEBP=') and w.endswith('\n') and w.count('\n') == 1
md = hashlib.md5(w[:-1].encode()).hexdigest()
assert md.startswith('843b34cf'), 'la línea WEBP cambió'
L.insert(ia[0] + 1, w[:-1])
open(f'{P}/app/index.html', 'w', encoding='utf-8').write('\n'.join(L))
print('md5 línea WEBP', md[:8], '| línea', ia[0] + 2, '| bytes app', os.path.getsize(f'{P}/app/index.html'))
