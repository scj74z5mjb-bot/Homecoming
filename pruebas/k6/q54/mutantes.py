"""Mutantes K123 en copias de app; las borra siempre."""
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
SRC = (ROOT / 'app/index.html').read_text(encoding='utf-8')
NODE = os.environ.get('NODE', 'node')
MUTANTES = [
    ('hoja_casillas_marcadas', 'hoja.cjs', '<input type="checkbox" data-q54=', '<input type="checkbox" checked data-q54='),
    ('hoja_incluye_ya_pagada', 'hoja.cjs', ' && !monthRegular(d, ym).length', ''),
    ('hoja_baja_saldo', 'hoja.cjs', 'return { id: uid(), debt: d.id, date: fechaDe(d), total, interest, ins, antes: 1 };', 'd.balance=cents(B-(total-interest-ins));return { id: uid(), debt: d.id, date: fechaDe(d), total, interest, ins, antes: 1 };'),
    ('cuenta_interes_desde_b', 'cuenta.py', 'interest = cuotas ? 0 : estInterest(S0, apr, S.cur);', 'interest = cuotas ? 0 : estInterest(B, apr, S.cur);'),
    ('cuenta_deshacer_sube', 'cuenta.py', 'k=last.antes===1?0:principalOf(last)', 'k=principalOf(last)'),
    ('cuenta_acepta_otro_mes', 'cuenta.py', 'return p.date.slice(0,7)>=lo;', 'return true;'),
    ('p15_minimo_sin_ceil', 'cuenta.py', 'Math.ceil(d.min - .005)', 'd.min'),
    ('p3_recorta_cuota_al_saldo', 'cuenta.py', 'total = cuotas ? cents(d.min) : Math.ceil(d.min - .005), ins', 'total = Math.min(+d.balance || 0, cuotas ? cents(d.min) : Math.ceil(d.min - .005)), ins'),
    ('p17_redondea_el_tope', 'cuenta.py', 'const disponible = total - ins;', 'const disponible = Math.round(total - ins);'),
    ('fechas_incluye_el_dia_actual', 'cuenta.py', 'dueThisMonth(d) < dia', 'dueThisMonth(d) <= dia'),
    ('fechas_vencimiento_fijo_en_cinco', 'cuenta.py', 'dueThisMonth(d) < dia', '5 < dia'),
]
for nombre, prueba, antes, despues in MUTANTES:
    assert SRC.count(antes) == 1, (nombre, SRC.count(antes))
    app = ROOT / f'app/mutante-q54-{nombre}.html'
    app.write_text(SRC.replace(antes, despues), encoding='utf-8')
    try:
        comando = [NODE, str(ROOT / 'pruebas/k6/q54/hoja.cjs')] if prueba.endswith('.cjs') else [sys.executable, str(ROOT / 'pruebas/k6/q54/cuenta.py')]
        run = subprocess.run(comando, cwd=ROOT, env=dict(os.environ, APP=str(app)), capture_output=True, text=True)
        lineas = (run.stdout + run.stderr).strip().splitlines()
        print(nombre, run.returncode, lineas[-1] if lineas else 'sin salida')
        assert run.returncode != 0, 'VIVE ' + nombre
    finally:
        app.unlink(missing_ok=True)
print(f'{len(MUTANTES)} de {len(MUTANTES)} mutantes Q54 mueren')
