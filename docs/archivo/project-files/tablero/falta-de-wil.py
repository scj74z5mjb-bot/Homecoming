#!/usr/bin/env python3
"""Filas abiertas de docs/PENDIENTES.md (rama claude/tablero) que tienen a Wil de dueño
o que dicen que esperan algo de él. Uso, desde el repo:
  git fetch origin claude/tablero && git show origin/claude/tablero:docs/PENDIENTES.md > /tmp/p.md
  python3 falta-de-wil.py /tmp/p.md
Saca candidatas; cuáles bloquean la beta lo decidió Tablero leyendo cada fila (no el script)."""
import re, sys
md = sys.argv[1] if len(sys.argv) > 1 else 'docs/PENDIENTES.md'
ESPERA = re.compile(r'espera (a |que |la respuesta de |el sí de )?Wil|Wil elige|decide Wil|necesita el sí de Wil|tarjeta.*Wil|pregunta a Wil')
n = 0
for l in open(md, encoding='utf-8'):
    if not re.match(r'^\| [PK]\d{3} \|', l):
        continue
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if c[5] in ('hecho', 'descartado', 'unida'):
        continue
    if 'Wil' in c[4] or ESPERA.search(c[6]):
        n += 1
        print('%s | %s | %s' % (c[0], c[4], c[5]))
print('%d filas' % n)
