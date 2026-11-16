"""P007 · contraste (WCAG 2.x) de los colores de grupo (--g-*) y del anillo (--ring-*) contra la tarjeta y el riel de la barrita (--hair),
de día y de noche, y la menor distancia entre dos colores de la misma paleta con visión normal y simulando daltonismo (Machado 2009, severidad 1).
Los hex se leen de app/index.html (líneas de :root), no se copian a mano. «riel-propuesto»: el riel con el fondo de la pantalla (--ink)."""
import re, sys, itertools, math
SRC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/wt007/app/index.html'
css = ''
for ln in open(SRC, encoding='utf-8'):
    if ':root' in ln[:40] and ('--g-' in ln or '--ring-' in ln): css += ln
    elif '--hair:' in ln or '--ink:' in ln or '--cta:' in ln:
        css += (':root.light{' if ('--ink:#F6F1E7' in ln or '#D3CEC4' in ln or '--cta:#304DB5' in ln) else ':root{') + ln.strip() + '\n'
def toks(sel_light):
    out = {}
    for ln in css.splitlines():
        light = 'light' in ln.split('{')[0]
        if light != sel_light: continue
        for k, v in re.findall(r'--([a-z0-9-]+):(#[0-9A-Fa-f]{6})', ln): out[k] = v
    return out
night, day = toks(False), toks(True)
for k in night:  # el día hereda lo que no redefine
    day.setdefault(k, night[k])
def lin(c): c /= 255; return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def rgb(h): return [int(h[i:i+2], 16) for i in (1, 3, 5)]
def L(h): r, g, b = map(lin, rgb(h)); return .2126*r + .7152*g + .0722*b
def cr(a, b): x, y = sorted([L(a), L(b)]); return (y + .05) / (x + .05)
M = {'deutan': [[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
     'protan': [[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
     'tritan': [[1.255528,-0.076749,-0.178779],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]]}
def sim(h, k):
    v = [lin(c) for c in rgb(h)]
    if k == 'normal': return v
    m = M[k]; return [max(0, min(1, sum(m[i][j]*v[j] for j in range(3)))) for i in range(3)]
def lab(v):
    X = (.4124*v[0]+.3576*v[1]+.1805*v[2])/.95047; Y = .2126*v[0]+.7152*v[1]+.0722*v[2]; Z = (.0193*v[0]+.1192*v[1]+.9505*v[2])/1.08883
    f = lambda t: t ** (1/3) if t > .008856 else 7.787*t + 16/116
    return 116*f(Y)-16, 500*(f(X)-f(Y)), 200*(f(Y)-f(Z))
def de(a, b): return math.dist(lab(a), lab(b))
CARD = {'día': '#FBF8F1', 'noche': '#272E3D'}
for tema, T in [('día', day), ('noche', night)]:
    print(f'hoy, --cta {T["cta"]} ({tema}): tarjeta {cr(T["cta"], CARD[tema]):.2f} riel {cr(T["cta"], T["hair"]):.2f}')
for nom, pref in [('grupos (--g-*)', 'g-'), ('anillo (--ring-*)', 'ring-')]:
    print('==', nom)
    for tema, T in [('día', day), ('noche', night)]:
        cs = {k: v for k, v in T.items() if k.startswith(pref)}
        print(f'  {tema}: ' + ', '.join(f'{k}={v} tarjeta {cr(v, CARD[tema]):.2f} riel {cr(v, T["hair"]):.2f} riel-propuesto(--ink) {cr(v, T["ink"]):.2f}' for k, v in cs.items()))
        for vis in ['normal', 'deutan', 'protan', 'tritan']:
            pares = sorted((de(sim(a, vis), sim(b, vis)), ka, kb) for (ka, a), (kb, b) in itertools.combinations(cs.items(), 2))
            print(f'    {vis}: par más parecido {pares[0][1]}/{pares[0][2]} ΔE {pares[0][0]:.1f}; siguiente {pares[1][1]}/{pares[1][2]} ΔE {pares[1][0]:.1f}')
