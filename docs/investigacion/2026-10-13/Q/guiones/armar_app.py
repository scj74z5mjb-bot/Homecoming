# Rearma maq-Q/app/index.html (y maq-Q/index.html) = maq-Q/index.sinwebp.html + la línea const WEBP= justo después de la línea que empieza con «const ART={».
# La línea sale de webp.line.txt (md5 con su salto 196524d9). No imprime nunca su contenido. Los demás archivos de la app salen de maq-v757 (la base v7.57).
# La Q (14 oct, tarde) trae además en app/stk/ las siete capas del barrio (barrio-*), que salen de SP/imagenes/.
# Uso: python3 armar_app.py [Q ...]   (por defecto Q)
import os, sys, hashlib, shutil
BARRIO = {'barrio-escena-dia.webp': '590dd4b5', 'barrio-escena-noche.webp': 'ad8d8e1c', 'barrio-perro-dia.png': '99d81a05', 'barrio-perro-noche.png': 'd7b55526',
          'barrio-estrellas-a.png': '45e2cc94', 'barrio-estrellas-b.png': '85c5f277', 'barrio-ventanas-brillo.png': '14835e01'}   # las capas de la maqueta del barrio (docs/investigacion/2026-10-14/casa-weave/barrio/), md5 de las copias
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
    if m == 'Q':   # 14 oct (tarde): las capas del barrio para la bienvenida (solo la Q; bloque 13 de ed_q.py); salen de SP/imagenes/ (preparar_base.sh las copia del repo: Q/imagenes/barrio-*).
        # La imagen fija de la mañana (escena-bienvenida-780.webp, bloque 12) ya no la usa nadie: salió del armado (el archivo sigue en Q/imagenes/ por la historia).
        for nom, md in BARRIO.items():
            im = f'{SP}/imagenes/{nom}'
            assert os.path.isfile(im) and hashlib.md5(open(im, 'rb').read()).hexdigest().startswith(md), f'falta o cambió imagenes/{nom}'
            shutil.copy(im, f'{D}/app/stk/{nom}')
        if os.path.exists(f'{D}/app/stk/escena-bienvenida-780.webp'): os.remove(f'{D}/app/stk/escena-bienvenida-780.webp')   # una carpeta de trabajo armada antes la traía
    print(m, '| línea', ia[0] + 2, '| bytes app', os.path.getsize(f'{D}/app/index.html'), '| md5 con WEBP', hashlib.md5(out.encode()).hexdigest()[:8])
