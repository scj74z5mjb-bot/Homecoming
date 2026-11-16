# Comprueba que el recorrido de la v8 (inventario.js) halló exactamente los lugares con dibujo que la página pone a votar o muestra.
# Falla (sale con 1) si aparece un lugar que la página no tiene o si falta uno. Uso: python3 verificar.py datos/inventario-light.json [...]
import json, sys
ESPERADO = {('juego (flotando)', 'bienvenida'), ('cards', '#wizBanner'), ('cards', 'paso 1 de Armá tu plan'), ('mug', '#tipCard'),
            ('tarrito (jar*)', '#toast'), ('sticker (stk_*)', 'álbum'), ('sticker grande', '#stkBig')}
def lugar(d):
    c, z, w = d['clave'], d['zona'], d['dentro']
    if c.startswith('data:') and z == 'bienvenida': return ('juego (flotando)', 'bienvenida')
    if c.startswith('jar') and w == '#toast': return ('tarrito (jar*)', '#toast')
    if c.startswith('stk_'): return ('sticker (stk_*)', 'álbum')
    if c.startswith('stk-') and w == '#stkBig': return ('sticker grande', '#stkBig')
    if c == 'cards' and z == 'bienvenida': return ('cards', 'paso 1 de Armá tu plan')
    return (c, w or z)
mal = 0
for f in sys.argv[1:]:
    P = json.load(open(f)); vistos = set(); errores = [p for p in P if p.get('error') or p.get('errores')]
    for p in P:
        for d in p.get('dibujos', []): vistos.add(lugar(d))
    extra, falta = vistos - ESPERADO, ESPERADO - vistos
    print(f, '·', len(P), 'paradas ·', len(vistos & ESPERADO), 'de', len(ESPERADO), 'lugares esperados', '· de más:', sorted(extra) or 'ninguno', '· faltan:', sorted(falta) or 'ninguno', '· paradas con error:', len(errores))
    if extra or falta or errores: mal = 1
print('FALLA' if mal else 'BIEN'); sys.exit(mal)
