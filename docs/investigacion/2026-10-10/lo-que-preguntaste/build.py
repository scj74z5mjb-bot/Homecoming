#!/usr/bin/env python3
# Arma «Lo que me preguntaste» (un solo HTML para el visor) y fuentes.md.   SP=... python build.py [SALIDA.html]
# Salida: $SP/lo-que-preguntaste/index.html. ASCII puro. Nunca se imprime ni se lee la linea const WEBP=.
import os, sys, re, html
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..', '..'))
import datos as D
SP = os.environ.get('SP', '/tmp')

def leer(rel): return open(os.path.join(RAIZ, rel), encoding='utf-8').read()
def esc(s): return html.escape(s, quote=True)
def md(s):
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    return s
def nf(f): return f.replace('@otra:', '[otra rama] ').replace('@beta:', '[beta-prueba] ')

# ---- prompts: el texto exacto que se copia sale del archivo fuente
def bloques(txt): return re.findall(r'```\n(.*?)\n```', txt, flags=re.S)
def prompt(box):
    t = leer(box['fuente']); m = box['modo']
    if m == 'cita':
        return '\n'.join(re.sub(r'^> ?', '', l) for l in t.split('\n') if l.startswith('>'))
    if m == 'cerca': return bloques(t)[0]
    if m == 'stickers':
        b = bloques(t)[0].split('\n')
        b = [l for l in b if not re.match(r'^0[1-8] · ', l)]
        b = [l.replace('stickers 01 to 04', 'stickers 09 to 12') for l in b]
        return '\n'.join(b)
    bl = bloques(t); com = bl[0]; suj = bl[1 if m == 'plan1' else 2].split('\n')[1:]
    if m == 'plan1': assert com.count('envelope, receipt, clock.') == 1; com = com.replace('envelope, receipt, clock.', 'envelope, receipt, clock, balance scale.')
    return com + '\n\n' + '\n'.join(suj)

def frases():
    t = leer(D.CONSEJOS_FILE); grupos = []
    for sec in re.split(r'^## ', t, flags=re.M)[1:]:
        nom = sec.split('\n')[0]; items = []
        L = sec.split('\n')
        for i, l in enumerate(L):
            m = re.match(r'^(\d+)\. (.+)$', l)
            if m: items.append((int(m.group(1)), m.group(2).strip()))
        grupos.append((re.sub(r'\s*\(.*$', '', nom).strip(), items))
    return grupos

def caja(c):
    return (f'<div class="p-resp"><label class="p-lab" for="n-{c}">Tu comentario (opcional)</label>'
            f'<textarea class="p-nt" id="n-{c}" data-n="{c}" rows="2" autocomplete="off" placeholder="Escribí lo que quieras."></textarea></div>')
def src_html(src):
    return '<p class="p-src">Fuente: ' + ' · '.join(f'<code>{esc(nf(f))}</code>: <q>{esc(q.replace("**",""))}</q>' for f, q in src) + '</p>'
def cp(pid, rot, texto, extra=''):
    return (f'<div class="p-pbox"><p class="p-rot">{esc(rot)}</p><pre class="p-pre" id="pre-{pid}" tabindex="0">{esc(texto)}</pre>'
            f'<button type="button" class="p-cp" data-pre="pre-{pid}" aria-label="Copiar: {esc(rot)}">Copiar</button><p class="p-cpok" id="pre-{pid}-m" role="status"></p></div>')

def tabla_html(rows):
    return '<div class="p-r">' + ''.join(f'<div class="p-fila3"><b>{esc(a)}</b><span><b>Antes:</b> {esc(b)}</span><span><b>Después:</b> {esc(c)}</span></div>' for a, b, c in rows) + '</div>'

def card_a(c):
    s = f'<section class="p-q" id="{c["code"]}" data-code="{c["code"]}"><div class="p-qh"><span class="p-qn">{c["code"]}</span><h2>{esc(c["t"])}</h2></div>'
    s += f'<p class="p-wq">Dijiste: «{esc(c["w"])}»</p><p class="p-ctx">{md(c["q"])}</p><div class="p-r">'
    for p in c['r']:
        s += tabla_html(c['tabla']) if p == 'TABLA' else f'<p>{md(p)}</p>'
    s += '</div>' + f'<div class="p-ya2"><b>¿Ya estaba contestada o construida?</b> {md(c["ya"])}</div>'
    if c['ops']:
        s += '<div class="p-ops" role="list">' + ''.join(f'<div class="p-op" role="listitem"><b>{l}</b><span>{md(t)}</span></div>' for l, t in c['ops']) + '</div>'
    if c['rec']: s += f'<p class="p-rec"><b>Mi recomendación:</b> {md(c["rec"])}</p>'
    return s + caja(c['code']) + src_html(c['src']) + '</section>'

def card_bv():
    b = D.BV
    s = f'<section class="p-q" id="BV" data-code="BV"><div class="p-qh"><span class="p-qn">BV</span><h2>{esc(b["t"])}</h2></div><p class="p-wq">Dijiste: «{esc(b["w"])}»</p><div class="p-r">'
    s += ''.join(f'<div class="p-fila3"><b>{esc(c)} · {esc(n)}</b><span>{esc(t)}</span></div>' for c, n, t in b['filas'])
    s += f'</div><p class="p-nota">{md(b["verif"])}</p><div class="p-confirm"><b>Tres cosas para que confirmes</b>' + ''.join(f'<p>{md(x)}</p>' for x in b['confirmar']) + '</div>'
    return s + caja('BV') + src_html(b['src']) + '</section>'

def card_prompt(p):
    s = f'<section class="p-q" id="{p["code"]}" data-code="{p["code"]}"><div class="p-qh"><span class="p-qn">{p["code"]}</span><h2>{esc(p["t"])}</h2></div><p class="p-wq">Dijiste: «{esc(p["w"])}»</p><p class="p-ctx">{md(p["nota"])}</p>'
    for b in p['boxes']: s += cp(b['id'], b['rot'], prompt(b))
    return s + caja(p['code']) + src_html([(b['fuente'], 'prompt copiado de este archivo') for b in p['boxes']]) + '</section>'

def card_t8():
    t = D.T8
    s = f'<section class="p-q" id="T8" data-code="T8"><div class="p-qh"><span class="p-qn">T8</span><h2>{esc(t["t"])}</h2></div><p class="p-wq">Dijiste: «{esc(t["w"])}»</p><p class="p-ctx">{md(t["nota"])}</p>'
    for gi, (nom, items) in enumerate(frases()):
        tot = '\n\n'.join(x for _, x in items)
        s += f'<details class="p-q" style="margin-bottom:10px"{" open" if gi == 0 else ""}><summary class="p-sum"><span class="p-sumt"><span class="p-sumh">{esc(nom)} ({len(items)})</span></span></summary><div class="p-ya-body">'
        s += cp(f'T8g{gi}', f'Copiar las {len(items)} de este grupo juntas', tot)
        for n, x in items:
            s += f'<div class="p-fr"><span class="p-n">tip{n:02d}</span><p>{esc(x)}</p><pre class="p-pre" id="pre-T8-{n}" style="display:none">{esc(x)}</pre><button type="button" class="p-cp" data-pre="pre-T8-{n}" aria-label="Copiar tip{n:02d}">Copiar</button><p class="p-cpok" id="pre-T8-{n}-m" role="status"></p></div>'
        s += '</div></details>'
    return s + caja('T8') + src_html([(D.CONSEJOS_FILE, 'Las 56 frases que rotan en Tu plata (v7.57)')]) + '</section>'

def card_c():
    c = D.PARTE_C
    return (f'<section class="p-q" id="T4" data-code="T4"><div class="p-qh"><span class="p-qn">T4</span><h2>{esc(c["t"])}</h2></div><p class="p-wq">Dijiste: «{esc(c["w"])}»</p><p class="p-ctx">{md(c["txt"])}</p>'
            + caja('T4') + src_html(c['src']) + '</section>')

def ascii_seguro(h):
    def u(c):
        o = ord(c)
        if o < 0x10000: return '\\u%04x' % o
        o -= 0x10000; return '\\u%04x\\u%04x' % (0xD800 + (o >> 10), 0xDC00 + (o & 0x3FF))
    out = []
    for parte in re.split(r'(<script>.*?</script>)', h, flags=re.S):
        out.append(''.join(c if ord(c) < 128 else u(c) for c in parte) if parte.startswith('<script>') else ''.join(c if ord(c) < 128 else '&#%d;' % ord(c) for c in parte))
    return ''.join(out)

def construir():
    codes = ['BV'] + [c['code'] for c in D.A] + [p['code'] for p in D.PROMPTS] + ['T8', 'T4']
    body = '<h2 class="p-sec" id="bv">Bienvenida</h2>' + card_bv()
    body += '<h2 class="p-sec" id="a">Parte A · Explicaciones</h2><p class="p-gd">Una tarjeta por código. Las opciones llevan letra: escribí la letra en la caja.</p>' + ''.join(card_a(c) for c in D.A)
    body += '<h2 class="p-sec" id="b">Parte B · Prompts para copiar</h2><p class="p-gd">Cada caja trae el texto completo. Tocá «Copiar» y pegá en ChatGPT.</p>' + ''.join(card_prompt(p) for p in D.PROMPTS) + card_t8()
    body += '<h2 class="p-sec" id="c">Parte C · Recordatorio</h2>' + card_c()
    nav = ''.join(f'<a href="#{i}">{n}</a>' for i, n in [('bv', 'Bienvenida'), ('a', 'Explicaciones'), ('b', 'Prompts'), ('c', 'Recordatorio')])
    nav += ''.join(f'<a href="#{c["code"]}">{c["code"]}</a>' for c in D.A + D.PROMPTS + [D.T8, D.PARTE_C])
    aviso = ('Las explicaciones salen de los archivos de las dos ramas; cada tarjeta dice de cuál (fuentes.md las lista con la frase exacta). Lo que no encontré lo digo así: «no lo encontré». '
             'Los pasos de las tareas (X2, X3, X4, T6) salen de los documentos; no los probé en un iPhone. Las propuestas de texto (T10) y los dos prompts de la casa (T1) son míos.')
    t = open(f'{AQUI}/plantilla.html', encoding='utf-8').read()
    for marca, v in (('<!--@BODY@-->', body), ('<!--@NAV@-->', nav), ('<!--@AVISO@-->', esc(aviso)), ('/*@CODES@*/', str(codes).replace("'", '"'))):
        assert t.count(marca) == 1, marca
        t = t.replace(marca, v)
    t = ascii_seguro(t)
    assert 'const WEBP' not in t and all(ord(c) < 128 for c in t)
    return t

def fuentes_md():
    L = ['# Lo que me preguntaste: fuentes (10 oct 2026)', '', 'Cada explicación con el archivo y la frase exacta. `probar.py` comprueba que cada frase exista («otra rama» = `origin/claude/dreamy-faraday-wt46rh`; «beta-prueba» = `origin/beta-prueba`). Generado por `build.py`.', '']
    for c in [D.BV] + D.A + [D.PARTE_C]:
        L.append(f'## {c["code"]} · {c["t"]}'); L.append(f'- Dijo: «{c["w"]}»')
        for f, q in c['src']: L.append(f'- `{nf(f)}`: «{q}»')
        L.append('')
    for p in D.PROMPTS:
        L.append(f'## {p["code"]} · {p["t"]}')
        for b in p['boxes']: L.append(f'- `{b["fuente"]}` (modo {b["modo"]}): el prompt copiado sale de este archivo')
        L.append('')
    L += [f'## T8 · {D.T8["t"]}', f'- `{D.CONSEJOS_FILE}`: las 56 frases (22 consejos, 19 «¿Sabías que…?», 15 «Esto es para vos»)', '', '## Lo que no encontré', '- Los «6 consejos» como lista (hoy son 56 frases).', '- Una frase tuya que diga que con la app nativa el peso no importa (W46).', '- `num_bad` (los textos de la lista b) construido en la otra rama o en `beta-prueba` (W38, W35).', '- Qué es la «mate» de T10; qué se esperaba construir en X2.', '- El BCCR: si deja llamarlo desde el navegador y qué pide el registro (X1): hay que investigarlo.', '- El prompt de poses del zaguate (W16 a, «te paso el prompt»): no lo busqué ni lo incluí.', '']
    return '\n'.join(L)

if __name__ == '__main__':
    salida = sys.argv[1] if len(sys.argv) > 1 else f'{SP}/lo-que-preguntaste/index.html'
    os.makedirs(os.path.dirname(salida), exist_ok=True)
    open(salida, 'w', encoding='utf-8').write(construir())
    open(f'{AQUI}/fuentes.md', 'w', encoding='utf-8').write(fuentes_md())
    print(salida, os.path.getsize(salida), 'bytes')
