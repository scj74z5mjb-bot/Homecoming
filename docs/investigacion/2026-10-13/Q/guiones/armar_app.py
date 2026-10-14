# Rearma maq-Q/app/index.html (y maq-Q/index.html) = maq-Q/index.sinwebp.html + la línea const WEBP= justo después de la línea que empieza con «const ART={».
# La línea sale de webp.line.txt (md5 con su salto 196524d9). No imprime nunca su contenido. Los demás archivos de la app salen de maq-v757 (la base v7.57).
# La Q (14 oct) trae además app/stk/escena-bienvenida-780.webp (la escena de la bienvenida), que sale de SP/imagenes/.
# Uso: python3 armar_app.py [Q ...]   (por defecto Q)
import os, sys, hashlib, shutil
SP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
w = open(f'{SP}/webp.line.txt', encoding='utf-8').read()
assert w.startswith('const WEBP=') and w.endswith('\n') and w.count('\n') == 1
assert hashlib.md5(w.encode()).hexdigest().startswith('196524d9'), 'la línea WEBP cambió'
for m in sys.argv[1:] or ['Q']:
    D = f'{SP}/maq-{m}'
    L = open(f'{D}/index.sinwebp.html', encoding='utf-8').read().split('\n')
    assert not any(l.startswith('const WEBP=') for l in L), 'la copia sin WEBP trae una línea WEBP'
    ia = [k for k, l in enumerate(L) if l.startswith('const ART={')]
    assert len(ia) == 1, ia
    L.insert(ia[0] + 1, w[:-1])
    os.makedirs(f'{D}/app', exist_ok=True)
    for x in os.listdir(f'{SP}/maq-v757'):
        if x == 'index.html': continue
        s, d = f'{SP}/maq-v757/{x}', f'{D}/app/{x}'
        if os.path.isdir(s):
            if not os.path.exists(d): shutil.copytree(s, d)
        else: shutil.copy(s, d)
    out = '\n'.join(L)
    open(f'{D}/app/index.html', 'w', encoding='utf-8').write(out)
    open(f'{D}/index.html', 'w', encoding='utf-8').write(out)
    if m == 'Q':   # 14 oct: la escena de la bienvenida (solo la Q); la imagen sale de SP/imagenes/ (preparar_base.sh la copia del repo: Q/imagenes/escena-bienvenida-780.webp)
        im = f'{SP}/imagenes/escena-bienvenida-780.webp'
        assert os.path.isfile(im) and hashlib.md5(open(im, 'rb').read()).hexdigest().startswith('74434575'), 'falta o cambió imagenes/escena-bienvenida-780.webp'
        shutil.copy(im, f'{D}/app/stk/escena-bienvenida-780.webp')
    print(m, '| línea', ia[0] + 2, '| bytes app', os.path.getsize(f'{D}/app/index.html'), '| md5 con WEBP', hashlib.md5(out.encode()).hexdigest()[:8])
