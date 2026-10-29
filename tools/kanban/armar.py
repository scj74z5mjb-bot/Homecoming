#!/usr/bin/env python3
"""Arma el kanban de Wil desde docs/PENDIENTES.md y tools/kanban/titulos.json.

Uso: armar.py [salida.html] [--md PENDIENTES.md] [--titulos titulos.json]
Salida: el argumento, o la variable KANBAN_OUT, o tools/kanban/kanban-salida/kanban.html.
Solo librería estándar. Falla (código 1) si a alguna tarjeta le falta título, si un título
pasa de 60 caracteres o si el HTML de salida nombra un modelo."""
import argparse, json, os, re, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
COL_DE_ESTADO = {'abierto': 'por-hacer', 'sin comprobar': 'por-hacer', 'en curso': 'en-curso',
                 'después': 'despues', 'hecho': 'hecho', 'descartado': 'no-lo-quiero'}
PROHIBIDAS = re.compile(r'sonnet|opus|haiku|fable|claude-', re.I)

def leer_filas(md):
    filas = []
    for l in Path(md).read_text(encoding='utf-8').split('\n'):
        if not re.match(r'^\| [PK]\d{3} \|', l):
            continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) != 7:
            sys.exit('Fila con %d celdas: %s' % (len(c), c[0]))
        filas.append(dict(id=c[0], ped=c[1], hora=c[2], dueno=c[4], estado=c[5], ev=c[6]))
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
    tarjetas, faltan, largos = [], [], []
    for f in filas:
        if f['estado'] == 'unida':
            continue
        if f['estado'] not in COL_DE_ESTADO:
            sys.exit('Estado desconocido en %s: %s' % (f['id'], f['estado']))
        t = titulos.get(f['id'])
        if not t:
            faltan.append(f['id'])
            t = f['ped'][:60]
        if len(t) > 60:
            largos.append(f['id'])
        tarjetas.append(dict(id=f['id'], t=t, ped=f['ped'], hora=f['hora'], dueno=f['dueno'],
                             estado=f['estado'], ev=f['ev'], col=COL_DE_ESTADO[f['estado']],
                             junta=sorted(juntas.get(f['id'], []))))
    sobran = sorted(set(titulos) - {t['id'] for t in tarjetas})
    datos = json.dumps({'tarjetas': tarjetas}, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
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
        print('%d tarjetas, %d unidas, %d bytes -> %s' % (len(tarjetas), sum(len(v) for v in juntas.values()), len(html.encode('utf-8')), salida))
    if faltan:
        print('FALTA TÍTULO (se cortó el pedido a 60): ' + ', '.join(faltan)); mal = True
    if largos:
        print('TÍTULO DE MÁS DE 60: ' + ', '.join(largos)); mal = True
    if sobran:
        print('Títulos de tarjetas que ya no existen: ' + ', '.join(sobran))
    sys.exit(1 if mal else 0)

main()
