"""Mutantes de «Lo que viene» en copias temporales."""
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
SRC = (ROOT / 'app/index.html').read_text(encoding='utf-8')
NODE = os.environ.get('NODE', 'node')
MUTANTES = [
    ('empieza_abierto', 'class="viene48-b" aria-expanded="false" aria-controls="viene48-list"', 'class="viene48-b" aria-expanded="true" aria-controls="viene48-list"'),
    ('guarda_en_datos', 'boton.setAttribute(\'aria-expanded\', String(abierto)); lista.hidden = !abierto; reacomodar();', 'boton.setAttribute(\'aria-expanded\', String(abierto)); lista.hidden = !abierto; S.viene48=abierto; save(true); reacomodar();'),
    ('donar_sin_resize', 'lista.hidden = !abierto; reacomodar();', 'lista.hidden = !abierto;'),
]
for nombre, antes, despues in MUTANTES:
    assert SRC.count(antes) == 1, (nombre, SRC.count(antes))
    app = ROOT / f'app/mutante-viene48-{nombre}.html'
    app.write_text(SRC.replace(antes, despues), encoding='utf-8')
    try:
        run = subprocess.run([NODE, str(ROOT / 'pruebas/v8/viene48.cjs')], cwd=ROOT,
                             env=dict(os.environ, APP=str(app)), capture_output=True, text=True)
        lineas = (run.stdout + run.stderr).strip().splitlines()
        print(nombre, run.returncode, lineas[-1] if lineas else 'sin salida')
        assert run.returncode != 0, 'VIVE ' + nombre
    finally:
        app.unlink(missing_ok=True)
print(f'{len(MUTANTES)} de {len(MUTANTES)} mutantes Lo que viene mueren')
