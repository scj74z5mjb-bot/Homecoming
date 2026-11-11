#!/usr/bin/env python3
"""Arma el kanban de Wil desde docs/PENDIENTES.md y tools/kanban/titulos.json.

Uso: armar.py [salida.html] [--md PENDIENTES.md] [--titulos titulos.json]
Salida: el argumento, o la variable KANBAN_OUT, o tools/kanban/kanban-salida/kanban.html.
Solo librería estándar. Falla (código 1) si a alguna tarjeta le falta título, si un título
pasa de 60 caracteres o si el HTML de salida nombra un modelo.
Las filas cerradas (hecho, descartado) van al HTML con su id, su título y la evidencia
corta (hasta EV_CORTA caracteres); el texto completo sigue en docs/PENDIENTES.md.
Las cerradas cuya línea no cambia en git desde hace más de DIAS_FUERA días no van como tarjeta:
van en la lista «fuera» (id y fecha) y el HTML dice que están en docs/PENDIENTES.md. Una línea
que todavía no está en un commit cuenta como de hoy. KANBAN_HOY=AAAA-MM-DD fija el día."""
import argparse, datetime, json, os, re, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
COL_DE_ESTADO = {'abierto': 'por-hacer', 'sin comprobar': 'por-hacer', 'en curso': 'en-curso',
                 'después': 'despues', 'hecho': 'hecho', 'descartado': 'no-lo-quiero'}
CERRADAS = ('hecho', 'descartado')
EV_CORTA = 240

def corta(ev, n=EV_CORTA):
    """Evidencia corta: hasta n caracteres, cortada en un fin de frase si se puede."""
    ev = re.sub(r'cmsg_[A-Za-z0-9]+', 'mensaje', ev)
    if len(ev) <= n:
        return ev
    t = ev[:n]
    k = t.rfind('. ')
    if k >= n // 2:
        t = t[:k + 1]
    elif t.rfind(' ') >= n // 2:
        t = t[:t.rfind(' ')]
    # sin buen lugar para cortar (una ruta larga): se corta en n tal cual
    # que no quede una negrita ni un código a medias en pantalla
    if t.count('**') % 2:
        t = t[:t.rfind('**')]
    if t.count('`') % 2:
        t = t[:t.rfind('`')]
    return t.rstrip() + ' …'

EV_CABEZA, EV_COLA = 300, 600

def media(ev, cab=EV_CABEZA, cola=EV_COLA):
    """Evidencia de una fila abierta larga: el principio (qué es) y el final (lo último que pasó).
    Las filas se van escribiendo al final, así que lo más nuevo nunca se corta."""
    e = re.sub(r'cmsg_[A-Za-z0-9]+', 'mensaje', ev)
    if len(e) <= cab + cola + 60:
        return None
    a = corta(e, cab)[:-2].rstrip()
    t = e[-cola:]
    k = t.find('. ')
    if 0 <= k < cola // 2:
        t = t[k + 2:]
    elif 0 <= t.find(' ') < cola // 2:
        t = t[t.find(' ') + 1:]
    if t.count('**') % 2:
        t = t[t.find('**') + 2:]
    if t.count('`') % 2:
        t = t[t.find('`') + 1:]
    return a + ' […] ' + t.lstrip()

PROHIBIDAS = re.compile(r'sonnet|opus|haiku|fable|claude-', re.I)
DIAS_FUERA = 7

def fechas_de_linea(md):
    """{línea exacta: fecha (AAAA-MM-DD) del commit más nuevo que la escribió}, leído de git.
    Si no hay git o el archivo no está en el repo, devuelve {} y nada queda fuera."""
    try:
        md = Path(md).resolve()
        rel = md.relative_to(RAIZ)
        out = subprocess.run(['git', '-C', str(RAIZ), 'log', '--format=@@%cI', '-p', '--unified=0', '--', str(rel)],
                             capture_output=True, text=True, encoding='utf-8', timeout=120).stdout
    except Exception:
        return {}
    fechas, cuando = {}, None
    for l in out.split('\n'):
        if l.startswith('@@20'):
            cuando = l[2:12]
        elif l.startswith('+| ') and cuando and l[1:] not in fechas:
            fechas[l[1:]] = cuando
    return fechas

def leer_filas(md):
    filas = []
    for l in Path(md).read_text(encoding='utf-8').split('\n'):
        if not re.match(r'^\| [PK]\d{3} \|', l):
            continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) != 7:
            sys.exit('Fila con %d celdas: %s' % (len(c), c[0]))
        filas.append(dict(id=c[0], ped=c[1], hora=c[2], dueno=c[4], estado=c[5], ev=c[6], linea=l))
    return filas

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('salida', nargs='?')
    ap.add_argument('--md', default=str(RAIZ / 'docs' / 'PENDIENTES.md'))
    ap.add_argument('--titulos', default=str(AQUI / 'titulos.json'))
    a = ap.parse_args()
    salida = Path(a.salida or os.environ.get('KANBAN_OUT') or AQUI / 'kanban-salida' / 'kanban.html')
    filas = leer_filas(a.md)
    titulos = json.loads(Path(a.titulos).read_text(encoding='utf-8'))
    por_id = {f['id']: f for f in filas}
    def raiz(i, vistos=()):
        f = por_id[i]
        if f['estado'] != 'unida':
            return i
        m = re.match(r'Unida a ([PK]\d{3})', f['ev'])
        if not m or m.group(1) not in por_id or i in vistos:
            sys.exit('Unida sin destino válido: ' + i)
        return raiz(m.group(1), vistos + (i,))
    juntas = {}
    for f in filas:
        if f['estado'] == 'unida':
            juntas.setdefault(raiz(f['id']), []).append(f['id'])
    hoy = datetime.date.fromisoformat(os.environ.get('KANBAN_HOY') or datetime.datetime.now(datetime.timezone.utc).date().isoformat())
    limite = (hoy - datetime.timedelta(days=DIAS_FUERA)).isoformat()
    fechas = fechas_de_linea(a.md)
    tarjetas, faltan, largos, fuera = [], [], [], []
    for f in filas:
        if f['estado'] == 'unida':
            continue
        cuando = fechas.get(f['linea'])
        if f['estado'] in CERRADAS and cuando and cuando < limite and f['id'] not in juntas:
            fuera.append(dict(id=f['id'], f=cuando))
            continue
        if f['estado'] not in COL_DE_ESTADO:
            sys.exit('Estado desconocido en %s: %s' % (f['id'], f['estado']))
        t = titulos.get(f['id'])
        if not t:
            faltan.append(f['id'])
            t = f['ped'][:60]
        if len(t) > 60:
            largos.append(f['id'])
        cerrada = f['estado'] in CERRADAS
        c = dict(id=f['id'], t=t, ped='' if cerrada else f['ped'], hora=f['hora'], dueno=f['dueno'],
                 estado=f['estado'], ev=corta(f['ev']) if cerrada else f['ev'], col=COL_DE_ESTADO[f['estado']],
                 junta=sorted(juntas.get(f['id'], [])))
        if cerrada:
            c['corta'] = 1
        elif media(f['ev']):
            c['ev'] = media(f['ev'])
            c['corta'] = 2
        tarjetas.append(c)
    sobran = sorted(set(titulos) - {t['id'] for t in tarjetas} - {x['id'] for x in fuera})
    datos = json.dumps({'tarjetas': tarjetas, 'fuera': fuera, 'dias': DIAS_FUERA}, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    html = (AQUI / 'plantilla.html').read_text(encoding='utf-8').replace('{{DATOS}}', datos)
    mal = False
    prohibidas = sorted({m.group(0).lower() for m in PROHIBIDAS.finditer(html)})
    if prohibidas:
        if salida.exists():
            salida.unlink()
        print('EL HTML NOMBRA UN MODELO (%s); no se escribió.' % ', '.join(prohibidas)); mal = True
    else:
        salida.parent.mkdir(parents=True, exist_ok=True)
        salida.write_text(html, encoding='utf-8')
        print('%d tarjetas, %d unidas, %d fuera, %d bytes -> %s' % (len(tarjetas), sum(len(v) for v in juntas.values()), len(fuera), len(html.encode('utf-8')), salida))
    if faltan:
        print('FALTA TÍTULO (se cortó el pedido a 60): ' + ', '.join(faltan)); mal = True
    if largos:
        print('TÍTULO DE MÁS DE 60: ' + ', '.join(largos)); mal = True
    if sobran:
        print('Títulos de tarjetas que ya no existen: ' + ', '.join(sobran))
    sys.exit(1 if mal else 0)

if __name__ == '__main__':
    main()
