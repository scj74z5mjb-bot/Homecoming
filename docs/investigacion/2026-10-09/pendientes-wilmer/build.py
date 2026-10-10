#!/usr/bin/env python3
# Arma la pagina «Lo que espera tu decision» (un solo HTML para el visor) y lista.md.
#   SP=... python build.py [SALIDA.html]      (por defecto $SP/pendientes-wilmer/index.html)
# Las capturas salen de $SP/pendientes-wilmer/img/*.webp (las prepara imagenes.py a partir de capturas que ya existen).
# La salida queda en ASCII puro (entidades en el HTML, \uXXXX en el JS).
import os, sys, re, json, base64, html
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import datos as D
SP = os.environ['SP']; IMG = f'{SP}/pendientes-wilmer/img'
H = lambda s: html.escape(s.replace('`', ''))
def b64(n): return 'data:image/webp;base64,' + base64.b64encode(open(f'{IMG}/{n}.webp', 'rb').read()).decode('ascii')

# ---- numeracion: W para preguntas (q y viejas), T para tareas
W = []; T = []; wn = tn = 0
for it in D.ITEMS:
    if it['k'] == 'q':
        if 'code' not in it: wn += 1; it['code'] = f'W{wn}'
        W.append(it)
    elif it['k'] == 't':
        if 'code' not in it: tn += 1; it['code'] = f'T{tn}'
        T.append(it)
for it in W: it['ya'] = D.YA.get(it['code'])   # contestadas: siguen en la pagina, plegadas
VIEJAS = []
for v, cod in zip(D.VIEJAS, D.VIEJAS_COD):   # codigos estables (no se renumeran al sacar las contestadas)
    ops = [('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False)]
    if v[3]: ops += [('b', 'sigue abierta: la recomendada', 'Sigue abierta: seguí con la recomendada.', True), ('c', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela con captura antes.', False)]
    else: ops += [('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela con captura antes.', False)]
    VIEJAS.append(dict(k='v', code=cod, t=v[0], fecha=v[1], ctx=v[2], rec=v[3], src=v[4], ops=ops, g='v'))
TV = []
for x in D.TAREAS_VIEJAS:
    tn += 1; TV.append(dict(k='t', code=f'T{tn}', t=x[0], ctx=x[1], src=x[2], de=x[3], g='v'))

def nf(f): return f.replace(D.OT, '[otra rama] ')
def nq(q): return q.replace('**', '')
def src_html(src):
    return '<p class="p-src">Fuente: ' + ' · '.join(f'<code>{H(nf(f))}</code>: <q>{H(nq(q))}</q>' for f, q in src) + '</p>'

def fig(k, cap): return f'<figure class="p-fig"><img class="p-shot2" src="{b64(k)}" alt="{H(cap)}" loading="lazy" decoding="async"><figcaption>{H(cap)}</figcaption></figure>'

def opts(it, fila=False):
    s = f'<div class="p-opts{" p-fila" if fila else ""}" role="radiogroup" aria-labelledby="{it["code"]}-h">'
    for l, nom, d, rec in it['ops']:
        tag = ' <span class="p-tag rec">Recomendada</span>' if rec else ''
        s += (f'<div class="p-opt" data-q="{it["code"]}" data-c="{l}" data-on="0"><div class="p-cap"><span class="p-code">{it["code"]}{l}</span>{tag}</div>'
              f'<p class="p-desc">{H(d)}</p><button type="button" class="p-pick" role="radio" aria-checked="false">Elijo {it["code"]}{l}</button></div>')
    return s + '</div>'

def caja(c, tarea=False):
    rot = 'Una nota (opcional)' if tarea else 'En tus palabras (opcional)'
    return (f'<div class="p-resp"><label class="p-lab" for="n-{c}">{rot}</label>'
            f'<textarea class="p-nt" id="n-{c}" data-n="{c}" rows="2" autocomplete="off" placeholder="Escribí lo que quieras."></textarea></div>')

def ya_html(it, titulo, cuerpo, k='q'):
    # contestada: plegada, con la etiqueta y su respuesta en una linea; las opciones solo se ven al desplegar
    fecha, resp, _ = it['ya'][:3]; c = it['code']; etq = it['ya'][3] if len(it['ya']) > 3 else 'Contestada el ' + fecha
    return (f'<details class="p-q p-ya" id="{c}" data-code="{c}" data-g="{it["g"]}" data-k="{k}" data-ya="1"><summary class="p-sum"><span class="p-qn">{c}</span>'
            f'<span class="p-sumt">{titulo}<span class="p-tag ya">{H(etq)}</span><span class="p-r1">Tu respuesta: {H(resp)}</span></span></summary>'
            f'<div class="p-ya-body">{cuerpo}</div></details>')

def q_html(it):
    c = it['code']
    h3 = f'<h3 id="{c}-h" class="p-sumh" style="font-size:1.2rem;letter-spacing:-.02em">{H(it["t"])}</h3>'
    s = f'<p class="p-ctx">{H(it["ctx"])}</p>'
    if it.get('pasos'): s += f'<p class="p-pasos"><b>Para verlo:</b> {H(it["pasos"])}</p>'
    for k, cap in it.get('img', []): s += fig(k, cap)
    if it.get('rec'): s += f'<p class="p-nota">{H(it["rec"])}</p>'
    if it.get('flag'): s += f'<p class="p-flag">{H(it["flag"])}</p>'
    s += opts(it) + caja(c) + src_html(it['src'])
    if it.get('ya'): return ya_html(it, h3, '<p class="p-nota">Si querés cambiarla, elegí otra opción o escribí en la caja.</p>' + s)
    return (f'<section class="p-q" id="{c}" data-code="{c}" data-g="{it["g"]}" data-k="q" aria-labelledby="{c}-h"><div class="p-qh"><span class="p-qn">{c}</span>{h3}</div>' + s + '</section>')

def v_html(it):
    c = it['code']
    s = f'<section class="p-q p-v" id="{c}" data-code="{c}" data-g="v" data-k="q" aria-labelledby="{c}-h"><div class="p-qh"><span class="p-qn">{c}</span><h3 id="{c}-h" style="margin:0;font:700 1.05rem/1.3 var(--serif);overflow-wrap:anywhere">{H(it["t"])}<span class="p-fecha">{H(it["fecha"])}</span></h3></div>'
    s += f'<p class="p-ctx">{H(it["ctx"])}</p>'
    if it['rec']: s += f'<p class="p-nota">{H(it["rec"])}</p>'
    s += opts(it, True) + caja(c) + src_html(it['src'])
    return s + '</section>'

def c_html(it):
    c = it['code']
    h3 = f'<h3 id="{c}-h" class="p-sumh">{H(it["t"])}</h3>'
    s = f'<p class="p-ctx">{H(it["ctx"])}</p>' + (f'<a class="p-link" href="{H(it["enlace"][0])}" target="_blank" rel="noopener">{H(it["enlace"][1])}</a>' if it.get('enlace') else '')
    return ya_html(it, h3, s + caja(c) + src_html(it['src']), 'c')

def n_html(it):
    return f'<section class="p-q"><div class="p-qh"><h3 style="margin:0;font:700 1.2rem/1.25 var(--serif)">{H(it["t"])}</h3></div><p class="p-ctx">{H(it["ctx"])}</p>' + (f'<a class="p-link" href="{H(it["enlace"][0])}" target="_blank" rel="noopener">{H(it["enlace"][1])}</a>' if it.get('enlace') else '') + src_html(it["src"]) + '</section>'

def t_html(it):
    c = it['code']
    s = f'<section class="p-q p-task" id="{c}" data-code="{c}" data-g="{it["g"]}" data-k="t"><div class="p-qh"><span class="p-qn">{c}</span><h3 style="margin:0;font:700 1.1rem/1.3 var(--serif);overflow-wrap:anywhere">{H(it["t"])}</h3></div><p class="p-ctx" style="margin:0">{H(it["ctx"])}</p>'
    if it.get('donde'): s += f'<p class="p-pasos"><b>Dónde está el prompt:</b></p><p class="p-donde">{H(it["donde"])}</p>'
    if it.get('de'): s += f'<p class="p-nota">{H(it["de"])}</p>'
    for k, cap in it.get('img', []): s += fig(k, cap)
    if it.get('enlace'): s += f'<a class="p-link" href="{H(it["enlace"][0])}" target="_blank" rel="noopener">{H(it["enlace"][1])}</a>'
    s += f'<button type="button" class="p-pick p-tk" data-t="{c}" aria-pressed="false">Ya lo hice</button>' + caja(c, True) + src_html(it['src']) + '</section>'
    return s

def ascii_seguro(h):
    def u(c):
        o = ord(c)
        if o < 0x10000: return '\\u%04x' % o
        o -= 0x10000
        return '\\u%04x\\u%04x' % (0xD800 + (o >> 10), 0xDC00 + (o & 0x3FF))
    out = []
    for parte in re.split(r'(<script>.*?</script>)', h, flags=re.S):
        out.append(''.join(c if ord(c) < 128 else u(c) for c in parte) if parte.startswith('<script>') else ''.join(c if ord(c) < 128 else '&#%d;' % ord(c) for c in parte))
    return ''.join(out)

def construir():
    body = '<h2 class="p-sec" id="preguntas">Preguntas</h2><p class="p-gd">Elegís una opción. Cada una dice de dónde sale.</p>'
    # indice: un enlace por grupo con cuantas faltan (el JS completa el numero al responder)
    chip = lambda href, nom, g: f'<a href="{href}"><span>{H(nom)}</span><span class="p-chc" data-gn="{g}"></span></a>'
    nav = []
    for gid, gn, gd in D.GRUPOS:
        if any(i['g'] == gid and i['k'] in ('q', 'n') for i in D.ITEMS) or gid == 'v': nav.append(chip(f'#g-{gid}', gn.split(':')[0], gid))
    nav += [chip('#tareas', 'Tareas tuyas', 't'), '<a href="#fin"><span>Lo que se copia</span></a>']
    for gid, gn, gd in D.GRUPOS:
        its = [i for i in D.ITEMS if i['g'] == gid and i['k'] in ('q', 'n', 'c')] + (VIEJAS if gid == 'v' else [])
        if not its: continue
        body += f'<h3 class="p-gh" id="g-{gid}">{H(gn)}</h3>' + (f'<p class="p-gd">{H(gd)}</p>' if gd else '')
        for i in its: body += {'q': q_html, 'n': n_html, 'v': v_html, 'c': c_html}[i['k']](i)
        if gid == 'v': body += f'<p class="p-gd">{H(D.NOTA_RESUELTAS)}</p>'
    body += '<h2 class="p-sec" id="tareas">Tareas tuyas</h2><p class="p-gd">Cosas que tenés que hacer vos. Tocá «Ya lo hice» cuando las hagas.</p>'
    for gid, gn, gd in D.GRUPOS:
        its = [i for i in D.ITEMS if i['g'] == gid and i['k'] == 't'] + (TV if gid == 'v' else [])
        if not its: continue
        body += f'<h3 class="p-gh">{H(gn)}</h3>' + ''.join(t_html(i) for i in its)
    body += '<div class="p-box"><b>Lo que no pude confirmar:</b><ul>' + ''.join(f'<li>{H(x)}</li>' for x in D.NO_CONFIRMADO) + '</ul></div>'
    aviso = ('Las preguntas que ya contestaste (10 oct) quedan plegadas, con tu respuesta. Cada pregunta trae su captura cuando hace falta, los pasos para verla y de qué documento sale. '
             'Los pasos salen de las notas; no los probé en el enlace publicado. «Por semana» va en una página aparte.')
    t = open(f'{AQUI}/plantilla.html', encoding='utf-8').read()
    data = {i['code']: [o[0] for o in i['ops']] for i in W + VIEJAS}
    YAS = [i['code'] for i in D.ITEMS if i['k'] == 'c' or i.get('ya')]
    for marca, v in (('<!--@QUESTIONS@-->', body), ('<!--@NAV@-->', ''.join(nav)), ('<!--@AVISO@-->', H(aviso)),
                     ('/*@DATA@*/', json.dumps(data)), ('/*@TASKS@*/', json.dumps([i['code'] for i in T + TV])), ('/*@YA@*/', json.dumps(YAS))):
        assert t.count(marca) == 1, marca
        t = t.replace(marca, v)
    t = ascii_seguro(t)
    assert 'const WEBP' not in t and all(ord(c) < 128 for c in t)
    return t

def lista_md():
    L = ['# Lo que espera tu decisión: lista con fuentes (9 oct 2026)', '',
         'Cada ítem en una línea: código, pregunta, opciones y la fuente exacta (archivo y frase entre comillas). La página es `$SP/pendientes-wilmer/index.html`. '
         'Esta lista la genera `build.py` desde `datos.py`; `probar.py` comprueba que cada frase exista en su archivo.', '', '## Preguntas', '']
    def ops(i): return ' / '.join(f'({o[0]}) {o[1]}' + (' [recomendada]' if o[3] else '') for o in i['ops'])
    def fu(i): return '; '.join(f'`{nf(f)}`: «{nq(q)}»' for f, q in i['src'])
    for gid, gn, gd in D.GRUPOS:
        its = [i for i in D.ITEMS if i['g'] == gid and i['k'] in ('q', 'n', 'c')] + (VIEJAS if gid == 'v' else [])
        if not its: continue
        L += [f'### {gn}', '']
        for i in its:
            if i['k'] == 'c': L.append(f'- **{i["code"]}** {i["t"]} ({i["ya"][3] if len(i["ya"]) > 3 else "contestada el " + i["ya"][0]}: {i["ya"][1]}) Fuente: {fu(i)}')
            elif i['k'] == 'n': L.append(f'- **(nota)** {i["t"]}: {i["enlace"][0]}. Fuente: {fu(i)}')
            else: L.append(f'- **{i["code"]}** {i["t"]}{" (" + i["fecha"] + ")" if i.get("fecha") else ""}{" (contestada el " + i["ya"][0] + ": " + i["ya"][1] + ")" if i.get("ya") else ""} → {ops(i)}. Fuente: {fu(i)}' + (f' Aviso: {i["flag"]}' if i.get('flag') else ''))
        if gid == 'v': L += ['', f'*{D.NOTA_RESUELTAS}*']
        L.append('')
    L += ['## Tareas tuyas', '']
    for i in [x for x in D.ITEMS if x['k'] == 't'] + TV:
        L.append(f'- **{i["code"]}** {i["t"]}' + (f' (prompt: `{i["donde"]}`)' if i.get('donde') else '') + f'. Fuente: {fu(i)}')
    L += ['', '## Lo que no pude confirmar', ''] + [f'- {x}' for x in D.NO_CONFIRMADO]
    L += ['', f'Totales: {len([i for i in W if i["g"] != "x"])} preguntas nuevas, {len([i for i in W if i["g"] == "x"])} del otro chat, {len(VIEJAS) + len(D.RESUELTAS)} viejas ({len(D.RESUELTAS)} ya contestadas: plegadas en la página y en docs/DECISIONES.md), {len(T) + len(TV)} tareas ({len(TV)} viejas).', '']
    return '\n'.join(L)

def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else f'{SP}/pendientes-wilmer/index.html'
    open(salida, 'w', encoding='utf-8').write(construir())
    open(f'{AQUI}/lista.md', 'w', encoding='utf-8').write(lista_md())
    print(salida, os.path.getsize(salida), 'bytes;', len(W), 'preguntas,', len(VIEJAS), 'viejas,', len(T) + len(TV), 'tareas')
main()
