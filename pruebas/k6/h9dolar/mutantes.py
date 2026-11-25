"""Mutantes del cambio H9 en dólares; borra las copias en finally."""
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
SRC = (ROOT / 'app/index.html').read_text(encoding='utf-8')
NODE = os.environ.get('NODE', 'node')
MUTANTES = [
    ('vuelve_half', 'S.budget+plan,S.method', 'S.budget+amt/2,S.method'),
    ('sin_terminas_despues', "+(n>0||tarde>0?'':wiSame())", "+(n>0?'':wiSame())"),
]
for nombre, antes, despues in MUTANTES:
    assert SRC.count(antes) == 1, (nombre, SRC.count(antes))
    app = ROOT / f'app/mutante-h9dolar-{nombre}.html'
    app.write_text(SRC.replace(antes, despues), encoding='utf-8')
    try:
        run = subprocess.run([NODE, str(ROOT / 'pruebas/k6/h9dolar/terminas.cjs')], cwd=ROOT,
                             env=dict(os.environ, APP=str(app)), capture_output=True, text=True)
        lineas = (run.stdout + run.stderr).strip().splitlines()
        print(nombre, run.returncode, lineas[-1] if lineas else 'sin salida')
        assert run.returncode != 0, 'VIVE ' + nombre
    finally:
        app.unlink(missing_ok=True)
print(f'{len(MUTANTES)} de {len(MUTANTES)} mutantes H9 dólar mueren')
