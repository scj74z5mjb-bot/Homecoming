"""Mutante K097: vuelve a ignorar el camino elegido."""
import os
from pathlib import Path
import subprocess
import sys
R=Path(__file__).resolve().parents[2];s=(R/'app/index.html').read_text();a="wiz.picked=true;wiz.pick=wiz.method=b.dataset.m;";b="wiz.method=b.dataset.m;";assert s.count(a)==1
p=R/'app/mutante-k097.html';p.write_text(s.replace(a,b))
try:
 q=subprocess.run([sys.executable,str(R/'pruebas/k6/k097.py')],cwd=R,env=dict(os.environ,APP=str(p)),capture_output=True,text=True);lines=(q.stdout+q.stderr).strip().splitlines();print('linea_anterior',q.returncode,lines[-1] if lines else 'sin salida');assert q.returncode!=0,'VIVE'
finally:p.unlink(missing_ok=True)
print('1 de 1 mutante K097 muere')
