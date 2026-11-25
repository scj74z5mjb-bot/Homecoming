"""Mutantes de H9 para el reparto mostrado; nunca cambia app/index.html."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
SRC = (ROOT / 'app/index.html').read_text(encoding='utf-8')
MUTANTES = [
    ('m_con_ceil', 'mostrado=Math.round(amt)', 'mostrado=Math.ceil(amt)'),
    ('para_vos_hacia_arriba', 'tuyo=mostrado-plan', 'tuyo=Math.ceil(half)'),
]
for nombre, antes, despues in MUTANTES:
    assert SRC.count(antes) == 1, (nombre, SRC.count(antes))
    app = ROOT / f'app/mutante-h9-{nombre}.html'
    app.write_text(SRC.replace(antes, despues), encoding='utf-8')
    temporal = Path(tempfile.mkdtemp(prefix='h9-mutante-'))
    try:
        copia = temporal / 'app'
        shutil.copytree(ROOT / 'app', copia)
        shutil.copyfile(app, copia / 'index.html')
        run = subprocess.run([sys.executable, str(ROOT / 'pruebas/v7116/h9_mas.py')],
                             cwd=ROOT, env=dict(os.environ, APPDIR=str(copia)), capture_output=True, text=True)
        lineas = (run.stdout + run.stderr).strip().splitlines()
        print(nombre, run.returncode, lineas[-1] if lineas else 'sin salida')
        assert run.returncode != 0, 'VIVE ' + nombre
    finally:
        app.unlink(missing_ok=True)
        shutil.rmtree(temporal)
print(f'{len(MUTANTES)} de {len(MUTANTES)} mutantes H9 mueren')
