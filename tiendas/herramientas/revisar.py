"""Prueba del empaque para tiendas. Falla (exit 1) si algo no cumple lo que piden Apple, Google o Capacitor.
Uso: python tiendas/herramientas/revisar.py [carpeta tiendas]
Fuentes de los límites (leídas el 14 nov 2026): App Store Connect (nombre y subtítulo 30, promo 170, descripción 4000,
palabras clave 100 bytes y cada una de más de 2 caracteres); Google Play answer/9859152 y 9866151 (título 30, corta 80,
completa 4000; ícono 512 de 32 bits; capturas con lado largo <= 2 veces el corto); Capacitor assets (íconos >= 1024,
arranque >= 2732)."""
import json, os, re, sys
from PIL import Image
T = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
F = []
def ok(cond, msg):
    print(('bien  ' if cond else 'MAL   ') + msg)
    if not cond: F.append(msg)
# 1. Fuentes de íconos y arranque
R = os.path.join(T, 'assets')
def im(n): return Image.open(os.path.join(R, n))
for n in ('icon-only.png', 'icon-background.png'):
    i = im(n); ok(i.size == (1024, 1024) and i.mode == 'RGB', f'{n}: 1024x1024 sin transparencia ({i.size}, {i.mode})')
fg = im('icon-foreground.png'); ok(fg.size == (1024, 1024) and fg.mode == 'RGBA', f'icon-foreground.png: 1024 con transparencia ({fg.mode})')
if fg.mode == 'RGBA':
    a = fg.getchannel('A'); ok(a.getpixel((0, 0)) == 0, 'icon-foreground.png: esquina transparente')
    bb = a.point(lambda v: 255 if v > 8 else 0).getbbox(); n = fg.size[0]; c = n / 2
    rmax = max(((x - c) ** 2 + (y - c) ** 2) ** .5 for x in (bb[0], bb[2]) for y in (bb[1], bb[3])) / n
    ok(0.15 <= rmax <= 66 / 108 / 2, f'icon-foreground.png: la marca cabe en la zona segura de Android y no es diminuta (radio {rmax:.3f} entre 0.150 y {66/108/2:.3f})')
ESPERA = {'splash.png': ((0xF6, 0xF1, 0xE7), (0x30, 0x4D, 0xB5)), 'splash-dark.png': ((0x20, 0x25, 0x32), (0xB5, 0xC6, 0xFF))}
for n, (fondo, barra) in ESPERA.items():
    i = im(n); ok(min(i.size) >= 2732 and i.mode == 'RGB', f'{n}: >= 2732 sin transparencia ({i.size}, {i.mode})')
    cols = {c for _, c in i.getcolors(1 << 24)}
    ok(i.getpixel((0, 0)) == fondo, f'{n}: fondo {fondo} ({i.getpixel((0, 0))})')
    ok(barra in cols and (0xF1, 0xB3, 0x8C) in cols, f'{n}: la marca está, con sus colores de ese tema')
# 2. Configuración de Capacitor
cfg = json.load(open(os.path.join(T, 'capacitor.config.json'), encoding='utf-8'))
ok(bool(re.fullmatch(r'[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+', cfg.get('appId', ''))), f"appId con forma válida ({cfg.get('appId')})")
ok('url' not in cfg.get('server', {}), 'la app usa sus archivos, no carga una página de internet (sin server.url)')
ok(os.path.isfile(os.path.join(T, cfg.get('webDir', '-'), 'index.html')), f"webDir tiene index.html ({cfg.get('webDir')})")
# 3. Ficha
txt = open(os.path.join(T, 'ficha-es.md'), encoding='utf-8').read()
C = dict(re.findall(r'<<<(\w+)\n(.*?)\n>>>', txt, re.S))
LIM = {'apple_nombre': 30, 'apple_subtitulo': 30, 'apple_promo': 170, 'google_titulo': 30, 'google_corta': 80, 'descripcion': 4000}
for k, lim in LIM.items():
    ok(k in C and 0 < len(C[k]) <= lim, f'{k}: {len(C.get(k, ""))} de {lim} caracteres')
pk = C.get('apple_palabras', '')
ok(0 < len(pk.encode('utf-8')) <= 100, f'apple_palabras: {len(pk.encode("utf-8"))} de 100 bytes')
ok(all(len(p.strip()) > 2 for p in pk.split(',')), 'apple_palabras: cada palabra tiene más de 2 caracteres')
nombre = (C.get('apple_nombre', '') + ' ' + C.get('apple_subtitulo', '')).lower()
rep = [p for p in pk.lower().split(',') if p.strip() and p.strip() in nombre]
ok(not rep, f'apple_palabras: no repite palabras del nombre o subtítulo {rep}')
todo = ' '.join(C.values()).lower()
PROHIBIDAS = ['beta', 'asesor', 'asesoría', 'asesoria', '#1', 'número 1', 'numero 1', 'no. 1', 'nº 1', 'top', 'mejor app', 'el mejor', 'la mejor',
              'gratis', 'free', 'descuento', 'oferta', 'nuevo', 'nueva app', 'android', 'google', 'iphone', 'pwa',
              'bac', 'bcr', 'banco nacional', 'banco de costa rica', 'davivienda', 'promerica', 'scotiabank', 'banco popular', 'coopenae',
              'lafise', 'sinpe', 'visa', 'mastercard', 'american express', 'amex', 'whatsapp', 'paypal',
              'sugef', 'bccr', 'banco central', 'aprobada por', 'avalada', 'garantizado', 'garantizada']
def esta(p, t):
    return re.search(r'(^|[^\w#])' + re.escape(p) + r'($|\W)', t) is not None
hall = [p for p in PROHIBIDAS if esta(p, todo)]
ok(not hall, f'sin palabras prohibidas ni marcas {hall}')
emo = [ch for ch in C.get('apple_nombre', '') + C.get('google_titulo', '') + C.get('google_corta', '') if ord(ch) > 0x2600]
ok(not emo, f'sin emojis ni símbolos en títulos {emo}')
print(f'\n{len(F)} fallas')
sys.exit(1 if F else 0)
