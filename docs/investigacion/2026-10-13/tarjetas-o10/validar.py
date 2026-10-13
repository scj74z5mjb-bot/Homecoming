#!/usr/bin/env python3
"""Valida tarjetas.json contra FORMATO.md y el encargo (brief.md).
Uso: python3 validar.py [tarjetas.json]   (sale con 1 si hay algún error)
"""
import json, re, sys, os

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..', '..', '..'))
IMAGENES = os.path.join(REPO, 'docs/investigacion/2026-10-05/finerd/imagenes')
ruta = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'tarjetas.json')

# citas de las palabras de la persona: tienen que estar COMPLETAS y, si se citan, tal cual en la fuente
CITAS = {
    'dis-o10-pordia-numero': ['«Lo de hacia abajo a la centena, apesta, pensemos cambiar el wording y buscar algo como: redondeado.»'],
    'dis-o10-30-19': ['«ok entonces no la caguemos con la 02c… pensemos en opciones que sí se puedan calcular bien y mostrar bien en ese espacio de ese tema»'],
    'dis-o10-36': ['«36% es lo que habíamos decidido, no sé por que el porcentaje tiene ese espacio»'],
    'dis-yapagaste-dia': ['«la opción 1 es la que sí vamos a usar porque no cuesta nada y solo es de programar para que el día de pago le pregunte a las personas si ya pagaste»',
                          '«debería de preguntar cuando te pagan?»'],
}
FUENTES = ['docs/ESTADO.md', 'docs/DECISIONES.md',
           'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md',
           'docs/investigacion/2026-10-13/tarjetas-o10/brief.md']

OBLIG = ['id', 'chat', 'columna', 'titulo', 'contexto', 'pregunta', 'opciones', 'version', 'codigo', 'fecha']
PROHIBIDAS = re.compile(r'wilmer|claude|chatgpt|gpt|astra|opus|sonnet|haiku|gemini|openai|anthropic', re.I)
CODIGOS_SUELTOS = re.compile(r'\b(?:W|T|S|U|F|N|PM|R)\d+[a-z]?\b')
TUTEO = re.compile(r'\b(tienes|puedes|quieres|eres|haces|sabes|prefieres|decides|elige|elegiste tú|tú|ti)\b', re.I)
MONTO_SIN_COMA = re.compile(r'₡\d{4,}')


def textos(t):
    """Todo texto visible de la tarjeta, salvo `codigo`, `version` y `id`."""
    for k in ('titulo', 'contexto', 'pregunta'):
        yield k, t.get(k, '')
    for o in t.get('opciones', []):
        yield 'opcion ' + o.get('letra', '?'), o.get('texto', '')
        yield 'porque ' + o.get('letra', '?'), o.get('porque', '')
    for f in t.get('fotos', []):
        yield 'foto pie', f.get('pie', '')
    for e in t.get('ejemplos', []):
        yield 'ejemplo nota', e.get('nota', '')


def validar(lista):
    err = []
    if not isinstance(lista, list) or not lista:
        return ['la raíz tiene que ser una lista con tarjetas']
    ids, ordenes = set(), []
    fuente_txt = ''
    for f in FUENTES:
        try:
            fuente_txt += open(os.path.join(REPO, f), encoding='utf-8').read()
        except OSError:
            pass
    for i, t in enumerate(lista):
        n = t.get('id', f'#{i}') if isinstance(t, dict) else f'#{i}'
        def E(m): err.append(f'{n}: {m}')
        if not isinstance(t, dict):
            E('no es un objeto'); continue
        for c in OBLIG:
            if not t.get(c):
                E(f'falta el campo «{c}»')
        if t.get('chat') != 'Diseño': E('chat tiene que ser «Diseño»')
        if t.get('columna') != 'te-toca': E('columna tiene que ser «te-toca»')
        if not re.fullmatch(r'dis-[A-Za-z0-9_-]+', str(t.get('id', ''))): E('el id no empieza con «dis-» o trae caracteres raros')
        if t.get('id') in ids: E('id repetido')
        ids.add(t.get('id'))
        o = t.get('orden')
        if not isinstance(o, int) or o < 32: E('orden tiene que ser un número desde 32')
        elif o in ordenes: E('orden repetido')
        else: ordenes.append(o)
        if t.get('fecha') != 'FECHA': E('fecha tiene que quedar en «FECHA» (la pone la coordinación)')
        if len(t.get('titulo', '')) > 200: E('título de más de 200 caracteres')
        if len(t.get('contexto', '')) > 1200: E(f'contexto de {len(t.get("contexto",""))} caracteres (tope 1,200)')
        if len(t.get('pregunta', '')) > 400: E('pregunta de más de 400 caracteres')
        ops = t.get('opciones', [])
        if not isinstance(ops, list) or not 2 <= len(ops) <= 4: E('tiene que haber de 2 a 4 opciones')
        else:
            letras = [x.get('letra') for x in ops]
            if letras != list('ABCDEF')[:len(ops)]: E(f'letras {letras}: tienen que ser A, B, C… sin repetir y en orden')
            rec = [x for x in ops if x.get('recomendada') is True]
            if len(rec) != 1: E(f'{len(rec)} recomendadas (tiene que haber una sola)')
            elif not rec[0].get('porque'): E('la recomendada no trae «porque»')
            elif ops[0] is not rec[0]: E('la recomendada tiene que ir primero')
            for x in ops:
                if not x.get('texto'): E(f'opción {x.get("letra")} sin texto')
                if x.get('recomendada') is not True and 'recomendada' in x: E(f'opción {x.get("letra")}: «recomendada» solo se pone en true')
        for f in t.get('fotos', []):
            s = f.get('src', '')
            if not s.startswith('PENDIENTE:'): E(f'foto con src «{s}»: tiene que empezar con PENDIENTE:')
            elif not os.path.isfile(os.path.join(IMAGENES, s[len('PENDIENTE:'):])): E(f'la foto {s} no existe en finerd/imagenes')
            if not f.get('pie'): E('foto sin pie')
        for e in t.get('ejemplos', []):
            for c in ('escribis', 'queda', 'nota'):
                if not e.get(c): E(f'ejemplo sin «{c}»')
        for donde, txt in textos(t):
            if PROHIBIDAS.search(txt): E(f'{donde}: trae «Wilmer» o un nombre de modelo ({PROHIBIDAS.search(txt).group(0)})')
            if CODIGOS_SUELTOS.search(txt): E(f'{donde}: código sin explicar ({CODIGOS_SUELTOS.search(txt).group(0)})')
            if TUTEO.search(txt): E(f'{donde}: parece tuteo ({TUTEO.search(txt).group(0)})')
            if MONTO_SIN_COMA.search(txt): E(f'{donde}: monto sin coma de miles ({MONTO_SIN_COMA.search(txt).group(0)})')
        for e in t.get('ejemplos', []):
            for c in ('escribis', 'queda'):
                if PROHIBIDAS.search(e.get(c, '')): E('ejemplo con nombre prohibido')
        for q in CITAS.get(n, []):
            if q not in t.get('contexto', ''): E(f'la cita completa no está en el contexto: {q[:50]}…')
            elif q.strip('«»') not in fuente_txt and q.strip('«».') not in fuente_txt: E(f'la cita no aparece tal cual en las fuentes: {q[:50]}…')
    return err


if __name__ == '__main__':
    lista = json.load(open(ruta, encoding='utf-8'))
    e = validar(lista)
    for x in e: print('FALLA', x)
    print(f'{len(lista)} tarjetas, {len(e)} fallas')
    sys.exit(1 if e else 0)
