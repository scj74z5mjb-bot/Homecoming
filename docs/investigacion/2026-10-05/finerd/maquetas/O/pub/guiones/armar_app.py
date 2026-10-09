# Reconstruye maq-O/app/index.html = index.sinwebp.html + la línea const WEBP= en su lugar. No imprime nunca el contenido de esa línea.
import os, hashlib
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
O = f'{SP}/maq-O'
L = open(f'{O}/index.sinwebp.html', encoding='utf-8').read().split('\n')
w = open(f'{O}/webp.line.txt', encoding='utf-8').read()
ia = [k for k, l in enumerate(L) if l.startswith('const ART={')]
assert len(ia) == 1
assert w.startswith('const WEBP=') and w.endswith('\n')
L.insert(ia[0] + 1, w[:-1])  # la línea WEBP va justo después de const ART= (en N: línea 708 → 709)
open(f'{O}/app/index.html', 'w', encoding='utf-8').write('\n'.join(L))
print('md5 linea WEBP', hashlib.md5(w[:-1].encode()).hexdigest()[:8], 'bytes app', os.path.getsize(f'{O}/app/index.html'))
